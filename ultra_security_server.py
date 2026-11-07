#!/usr/bin/env python3
"""
Ultra Security — HTTP Backend Server

This is the execution backend for the Ultra Security penetration-testing
platform. It owns ALL tool execution, caching, telemetry, and process
management, and exposes it over a plain HTTP API.

It deliberately does NOT speak MCP stdio. The MCP stdio bridge is a
separate process (ultra_security_mcp.py) that proxies to this backend
over HTTP. This separation is the core architectural fix this file
introduces: nothing in this file can ever corrupt an MCP JSON-RPC stream,
because this process doesn't have one — logging, print statements, and
any noisy third-party library output are all safe here.

Run directly:
    python3 ultra_security_server.py
"""

import json
import logging
import os
import shlex
import shutil
import sys
import uuid
from datetime import datetime
from typing import Any, Dict, Optional

from flask import Flask, jsonify, request

try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False

# Import core modules
from core.executor import CommandExecutor, build_command_from_template, DEFAULT_TOOL_TIMEOUT_SECONDS
from core.telemetry import Telemetry
from core.cache import SimpleCache
from core.process_manager import ProcessManager

# Import tool registry
from tools import ToolCategory, ToolDefinition, TOOL_REGISTRY

try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
except ImportError:
    pass

# ============================================================================
# LOGGING — safe to log anywhere in this process, including stdout.
# This process is an HTTP server, not an MCP stdio transport.
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("/tmp/ultra-security-server.log"),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger("ultra-security.server")

if not PSUTIL_AVAILABLE:
    logger.warning("psutil not available — system metrics will be limited")

# ============================================================================
# CONFIG
# ============================================================================
API_HOST = os.environ.get("ULTRA_SECURITY_HOST", "127.0.0.1")
API_PORT = int(os.environ.get("ULTRA_SECURITY_PORT", 8891))
SERVER_VERSION = "2.0.0"

BURP_API_URL = os.environ.get("BURP_API_URL", "http://127.0.0.1:1337")
BURP_API_KEY = os.environ.get("BURP_API_KEY", "")

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

# Initialize core modules
telemetry = Telemetry()
cache = SimpleCache()
process_manager = ProcessManager()


# These are the Python-backed functions implemented directly by this server.
# The other Python entries in the tool registry are currently reported as
# unavailable instead of being advertised as operational.
_IMPLEMENTED_PYTHON_FUNCTIONS = {
    "get_server_health_impl",
    "get_telemetry_impl",
    "get_cache_stats_impl",
}


def _get_tool_readiness(tool_name: str, tool: ToolDefinition) -> Dict[str, Any]:
    """Check registration and local prerequisites without executing a tool."""
    result: Dict[str, Any] = {
        "name": tool_name,
        "execution_type": tool.execution_type,
        "dangerous": bool(tool.dangerous),
    }

    if tool.execution_type == "cli":
        if not tool.command_template:
            result.update(status="missing_command_template")
            return result
        try:
            command = build_command_from_template(
                tool.command_template, {}, tool_name=tool_name
            )
            argv = shlex.split(command)
        except (TypeError, ValueError) as exc:
            result.update(status="invalid_command_template", detail=str(exc))
            return result
        if not argv:
            result.update(status="empty_command")
            return result

        executable = argv[0]
        resolved = shutil.which(executable)
        result["executable"] = executable
        if not resolved:
            result.update(status="missing_executable")
            return result
        result["resolved_path"] = resolved
        if tool.requires_root and hasattr(os, "geteuid") and os.geteuid() != 0:
            result.update(status="requires_root")
            return result
        result.update(status="available")
        return result

    if tool.execution_type == "python":
        if tool.python_function in _IMPLEMENTED_PYTHON_FUNCTIONS:
            result.update(status="available")
        else:
            result.update(
                status="not_implemented",
                detail="No server handler is registered for this Python function.",
            )
        return result

    if tool.execution_type == "api":
        result.update(
            status="not_implemented",
            detail="API execution is not implemented by the server dispatcher.",
        )
        return result

    result.update(
        status="unsupported_execution_type",
        detail=f"Unsupported execution type: {tool.execution_type}",
    )
    return result


def get_server_health_impl() -> Dict[str, Any]:
    """Report backend health and per-tool readiness without running tools."""
    tool_statuses = [
        _get_tool_readiness(name, tool)
        for name, tool in sorted(TOOL_REGISTRY.items())
    ]
    status_counts: Dict[str, int] = {}
    for item in tool_statuses:
        status = item["status"]
        status_counts[status] = status_counts.get(status, 0) + 1

    available_count = status_counts.get("available", 0)
    health_status = "healthy" if available_count == len(tool_statuses) else "degraded"
    return {
        "status": "success",
        "health_status": health_status,
        "service": "ultra-security-backend",
        "server_version": SERVER_VERSION,
        "total_tools": len(tool_statuses),
        "available_tools": available_count,
        "tool_status_counts": status_counts,
        "tools": tool_statuses,
        "telemetry": telemetry.snapshot(),
        "cache_stats": cache.stats(),
        "timestamp": datetime.utcnow().isoformat(),
    }


def get_telemetry_impl() -> Dict[str, Any]:
    """Return execution telemetry through the MCP utility tool."""
    return {"status": "success", "telemetry": telemetry.snapshot()}


def get_cache_stats_impl() -> Dict[str, Any]:
    """Return cache statistics through the MCP utility tool."""
    return {"status": "success", "cache_stats": cache.stats()}


# ============================================================================
# DISPATCH — runs a registered tool by name, used by both the sync and
# async (process-manager) routes below.
# ============================================================================

def run_tool(tool_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
    """Execute a tool by name using the ToolDefinition from the registry"""
    tool = TOOL_REGISTRY.get(tool_name)
    if tool is None:
        error_msg = f"Unknown tool '{tool_name}'"
        telemetry.record_execution(False, 0, tool=tool_name, error=error_msg)
        return {"status": "error", "message": error_msg}

    execution_id = str(uuid.uuid4())

    # Handle CLI tools
    if tool.execution_type == "cli":
        if not tool.command_template:
            error_msg = f"CLI tool '{tool_name}' has no command_template"
            telemetry.record_execution(False, 0, tool=tool_name, error=error_msg)
            return {"status": "error", "message": error_msg}

        executor = CommandExecutor(timeout=tool.timeout or DEFAULT_TOOL_TIMEOUT_SECONDS)
        result = executor.execute_cli(
            tool.command_template,
            params,
            tool_name=tool_name,
            timeout=tool.timeout
        )

        # Record telemetry
        duration = result.get("duration", 0)
        success = result.get("status") == "success"
        error = result.get("message", "") if not success else ""
        telemetry.record_execution(success, duration, tool=tool_name, error=error, execution_id=execution_id)

        return result

    # Handle Python tools
    elif tool.execution_type == "python":
        if tool.python_function:
            # Import and execute the function
            # For now, handle the built-in utility functions
            if tool.python_function == "get_server_health_impl":
                result = get_server_health_impl()
            elif tool.python_function == "get_telemetry_impl":
                result = get_telemetry_impl()
            elif tool.python_function == "get_cache_stats_impl":
                result = get_cache_stats_impl()
            else:
                # For other python functions, return not_implemented
                result = {
                    "status": "not_implemented",
                    "message": f"'{tool_name}' is not yet implemented — no operation was performed.",
                    "parameters": params,
                    "placeholder": True
                }
        else:
            result = {
                "status": "not_implemented",
                "message": f"'{tool_name}' has no python_function defined",
                "parameters": params,
                "placeholder": True
            }

        # Record telemetry
        success = result.get("status") == "success"
        telemetry.record_execution(success, 0, tool=tool_name, error=result.get("message", ""), execution_id=execution_id)
        return result

    # Handle API tools (not yet implemented)
    elif tool.execution_type == "api":
        result = {
            "status": "not_implemented",
            "message": f"'{tool_name}' API integration not yet implemented",
            "parameters": params,
            "placeholder": True
        }
        telemetry.record_execution(False, 0, tool=tool_name, error=result.get("message", ""), execution_id=execution_id)
        return result

    return {"status": "error", "message": f"Unsupported execution_type '{tool.execution_type}'"}


# ============================================================================
# ROUTES
# ============================================================================

@app.route("/health", methods=["GET"])
def health():
    readiness = get_server_health_impl()
    return jsonify({
        "status": "healthy",
        "readiness_status": readiness["health_status"],
        "service": "ultra-security-backend",
        "server_version": SERVER_VERSION,
        "total_tools": len(TOOL_REGISTRY),
        "available_tools": readiness["available_tools"],
        "tool_status_counts": readiness["tool_status_counts"],
        "telemetry": telemetry.snapshot(),
        "cache_stats": cache.stats(),
        "timestamp": datetime.utcnow().isoformat(),
    })


@app.route("/api/tools/registry", methods=["GET"])
def tools_registry():
    """Lets the MCP bridge discover tools dynamically at startup instead of
    hand-writing one @mcp.tool() wrapper per tool (see ultra_security_mcp.py).
    """
    return jsonify({
        name: {
            "description": t.description,
            "category": t.category.value,
            "execution_type": t.execution_type,
            "dangerous": t.dangerous,
            "input_schema": t.input_schema,
        }
        for name, t in TOOL_REGISTRY.items()
    })


@app.route("/api/tools/<tool_name>", methods=["POST"])
def run_tool_sync(tool_name: str):
    params = request.get_json(silent=True) or {}
    return jsonify(run_tool(tool_name, params))


@app.route("/api/tools/<tool_name>/async", methods=["POST"])
def run_tool_async(tool_name: str):
    params = request.get_json(silent=True) or {}
    job_id = process_manager.submit(tool_name, lambda: run_tool(tool_name, params))
    return jsonify({"job_id": job_id, "status": "submitted"})


@app.route("/api/processes/status/<job_id>", methods=["GET"])
def process_status(job_id: str):
    status = process_manager.status(job_id)
    if status is None:
        return jsonify({"status": "error", "message": "Unknown job_id"}), 404
    return jsonify(status)


@app.route("/api/processes/list", methods=["GET"])
def process_list():
    return jsonify(process_manager.list_jobs())


@app.route("/api/telemetry", methods=["GET"])
def api_telemetry():
    return jsonify(telemetry.snapshot())


@app.route("/api/cache/stats", methods=["GET"])
def api_cache_stats():
    return jsonify(cache.stats())


if __name__ == "__main__":
    logger.info("Ultra Security backend starting on %s:%s", API_HOST, API_PORT)
    logger.info("%d tools registered", len(TOOL_REGISTRY))
    app.run(host=API_HOST, port=API_PORT)
