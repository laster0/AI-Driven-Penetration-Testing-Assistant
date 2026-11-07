#!/usr/bin/env python3
"""
Ultra Security — MCP Stdio Bridge

Thin client that speaks MCP over stdio to Claude (or any MCP client) and
proxies every tool call to the Ultra Security HTTP backend
(ultra_security_server.py) over plain HTTP.

This process does ZERO tool execution itself — it has no subprocess calls,
no heavy logic, nothing that could misbehave on stdout. Its only job is
protocol translation. That's deliberate: it keeps the one process that
MUST stay stdout-clean as small and boring as possible.

CRITICAL: every logging handler in this file must target stderr, never
stdout. Nothing else in this file should print() either. This is what the
earlier stdout-corruption bug in this project's old single-process design
was actually about — see ARCHITECTURE_MIGRATION.md, §1.1 / §2.2.

Run via the MCP client config in ultra-security-mcp.json, or directly:
    python3 ultra_security_mcp.py --server http://127.0.0.1:8891
"""

import argparse
import inspect
import logging
import sys
from typing import Any, Dict, List, Optional, Union

import requests
from mcp.server.fastmcp import FastMCP

# ============================================================================
# LOGGING — stderr ONLY. Do not add a stdout or file handler here; put any
# file logging you need on the backend side instead.
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stderr)],
)
logger = logging.getLogger("ultra-security.bridge")


class UltraSecurityClient:
    """HTTP client to the Ultra Security backend. Mirrors the
    bridge/backend split pattern confirmed in HexStrike's HexStrikeClient,
    adapted and renamed for this project."""

    def __init__(self, server_url: str, timeout: int = 60):
        self.server_url = server_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        try:
            self.session.get(f"{self.server_url}/health", timeout=5)
            logger.info("Connected to Ultra Security backend at %s", self.server_url)
        except requests.RequestException as e:
            logger.warning("Backend not reachable yet at %s (%s) — will retry on first call", self.server_url, e)

    @staticmethod
    def _decode_response(response: requests.Response) -> Dict[str, Any]:
        """Decode backend JSON and preserve useful details for HTTP errors."""
        try:
            data = response.json()
        except ValueError:
            return {
                "status": "error",
                "message": f"Backend returned a non-JSON response (HTTP {response.status_code})",
                "http_status": response.status_code,
                "body": response.text[:500],
            }

        if response.status_code >= 400 and isinstance(data, dict):
            data.setdefault("status", "error")
            data.setdefault("http_status", response.status_code)
        return data

    def get(self, endpoint: str) -> Dict[str, Any]:
        try:
            resp = self.session.get(f"{self.server_url}/{endpoint}", timeout=self.timeout)
            return self._decode_response(resp)
        except requests.RequestException as e:
            return {"status": "error", "message": f"Backend request failed: {e}"}

    def post(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        try:
            resp = self.session.post(f"{self.server_url}/{endpoint}", json=data, timeout=self.timeout)
            return self._decode_response(resp)
        except requests.RequestException as e:
            return {"status": "error", "message": f"Backend request failed: {e}"}


def build_mcp(client: UltraSecurityClient) -> FastMCP:
    mcp = FastMCP("ultra-security")

    # ------------------------------------------------------------------
    # Explicitly-typed tools: use this pattern for any tool whose
    # parameters should show up with real types/descriptions in the MCP
    # schema (e.g. for the tools an LLM most needs good guidance on).
    # These are the most commonly used tools in this project's test suite.
    # ------------------------------------------------------------------

    @mcp.tool()
    def nmap_scan(target: str, scan_type: str = "-sV", ports: str = "", additional_args: str = "") -> Dict[str, Any]:
        """Run an Nmap version-detection scan against a target.

        Args:
            target: IP address or hostname to scan
            scan_type: Nmap scan type (default: -sV for version detection)
            ports: Optional port range to scan
            additional_args: Additional Nmap arguments
        """
        logger.info("nmap_scan -> %s", target)
        return client.post("api/tools/nmap_scan", {
            "target": target,
            "scan_type": scan_type,
            "ports": ports,
            "additional_args": additional_args,
        })

    @mcp.tool()
    def ocsp_check(certificate: str, issuer_certificate: str = "") -> Dict[str, Any]:
        """Check a certificate's revocation status via OCSP.

        Args:
            certificate: Path to the certificate file to check
            issuer_certificate: Optional path to the issuer's certificate
        """
        logger.info("ocsp_check -> %s", certificate)
        return client.post("api/tools/ocsp_check", {
            "certificate": certificate,
            "issuer_certificate": issuer_certificate,
        })

    @mcp.tool()
    def nslookup_dig(domain: str, dns_server: str = "", record_type: str = "A") -> Dict[str, Any]:
        """Perform DNS lookup using dig.

        Args:
            domain: Domain name to lookup
            dns_server: Optional DNS server to query (@ notation)
            record_type: DNS record type (A, AAAA, MX, etc.)
        """
        logger.info("nslookup_dig -> %s", domain)
        return client.post("api/tools/nslookup_dig", {
            "domain": domain,
            "dns_server": dns_server,
            "record_type": record_type,
        })

    @mcp.tool()
    def wafw00f_detection(target: str) -> Dict[str, Any]:
        """Detect WAF/IPS devices in front of a target.

        Args:
            target: Target URL or hostname
        """
        logger.info("wafw00f_detection -> %s", target)
        return client.post("api/tools/wafw00f_detection", {"target": target})

    @mcp.tool()
    def nikto_scan(target: str, ports: str = "80", tuning: str = "") -> Dict[str, Any]:
        """Run Nikto web server scanner.

        Args:
            target: Target URL or hostname
            ports: Port(s) to scan (default: 80)
            tuning: Nikto tuning options
        """
        logger.info("nikto_scan -> %s", target)
        return client.post("api/tools/nikto_scan", {
            "target": target,
            "ports": ports,
            "tuning": tuning,
        })

    # ------------------------------------------------------------------
    # Dynamic registration: every other tool the backend knows about gets
    # a generic proxy, discovered at startup from /api/tools/registry.
    # This is the piece that avoids HexStrike's ~130 hand-copied function
    # bodies — new tools added to the backend's TOOL_REGISTRY show up
    # here automatically on next restart, with no bridge code to write.
    #
    # The backend supplies each tool's JSON input schema. The proxy below
    # exposes a matching Python signature so FastMCP validates top-level
    # arguments instead of inventing a required literal "kwargs" field.
    # ------------------------------------------------------------------
    already_registered = {"nmap_scan", "ocsp_check", "nslookup_dig", "wafw00f_detection", "nikto_scan"}
    registry = client.get("api/tools/registry")
    if isinstance(registry, dict) and "status" not in registry:
        dynamic_count = 0
        for tool_name, meta in registry.items():
            if tool_name in already_registered:
                continue
            input_schema = meta.get("input_schema")
            if not isinstance(input_schema, dict):
                logger.warning("Skipping %s: backend registry omitted its input schema", tool_name)
                continue
            _register_generic_proxy(
                mcp,
                client,
                tool_name,
                meta.get("description", ""),
                input_schema,
            )
            dynamic_count += 1
        logger.info("Dynamically registered %d tools from backend", dynamic_count)
    else:
        logger.warning("Could not load tool registry from backend — only explicit tools available")

    return mcp


def _annotation_from_json_schema(schema: Dict[str, Any]) -> Any:
    """Translate the registry's JSON Schema types into Python annotations."""
    schema_type = schema.get("type")
    type_map = {
        "string": str,
        "integer": int,
        "number": float,
        "boolean": bool,
        "object": Dict[str, Any],
        "array": List,
    }

    if isinstance(schema_type, list):
        variants = [type_map.get(item, Any) for item in schema_type if item != "null"]
        annotation = Union[tuple(variants)] if len(variants) > 1 else (variants[0] if variants else Any)
        return Optional[annotation] if "null" in schema_type else annotation

    if schema_type == "array":
        item_type = _annotation_from_json_schema(schema.get("items", {}))
        return List[item_type]
    return type_map.get(schema_type, Any)


def _signature_from_input_schema(input_schema: Dict[str, Any]) -> inspect.Signature:
    """Create a FastMCP-visible signature from a registry JSON input schema."""
    properties = input_schema.get("properties", {})
    required = set(input_schema.get("required", []))
    parameters = []

    for name, property_schema in properties.items():
        annotation = _annotation_from_json_schema(property_schema)
        if name in required:
            default = inspect.Parameter.empty
        elif "default" in property_schema:
            default = property_schema["default"]
        else:
            annotation = Optional[annotation]
            default = None

        parameters.append(
            inspect.Parameter(
                name=name,
                kind=inspect.Parameter.KEYWORD_ONLY,
                default=default,
                annotation=annotation,
            )
        )

    return inspect.Signature(parameters, return_annotation=Dict[str, Any])


def _register_generic_proxy(
    mcp: FastMCP,
    client: UltraSecurityClient,
    tool_name: str,
    description: str,
    input_schema: Dict[str, Any],
) -> None:
    """Register a proxy with named, typed parameters from the backend schema."""

    def _proxy(**kwargs: Any) -> Dict[str, Any]:
        logger.info("%s -> backend", tool_name)
        return client.post(f"api/tools/{tool_name}", kwargs)

    _proxy.__name__ = tool_name
    _proxy.__doc__ = description or f"Proxy for backend tool '{tool_name}'."
    _proxy.__signature__ = _signature_from_input_schema(input_schema)
    mcp.tool(name=tool_name, description=description)(_proxy)


def main() -> None:
    parser = argparse.ArgumentParser(description="Ultra Security MCP stdio bridge")
    parser.add_argument("--server", default="http://127.0.0.1:8891", help="Ultra Security backend URL")
    args = parser.parse_args()

    client = UltraSecurityClient(args.server)
    mcp = build_mcp(client)
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
