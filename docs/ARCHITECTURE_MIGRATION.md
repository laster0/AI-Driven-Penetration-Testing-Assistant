# Ultra Security — Current Architecture

**Verified against the working tree on 2026-10-06.** This document describes the implementation that exists now. It replaces the earlier HexStrike-based proposal and its old `server.py` assumptions. Tool registration counts below were read from `tools.TOOL_REGISTRY`; registration does not imply that a tool is operational on every machine.

## Runtime architecture

Ultra Security has two separate processes:

| Process | Entry point | Responsibility | Transport |
|---|---|---|---|
| Backend | `ultra_security_server.py` | Owns the tool registry, execution, readiness checks, job tracking, telemetry, and HTTP API | Flask HTTP; defaults to `127.0.0.1:8891` |
| MCP bridge | `ultra_security_mcp.py` | Exposes MCP tools and forwards each call to the backend | MCP stdio to the client; HTTP to the backend |

The checked-in `ultra-security-mcp.json` launches the bridge with `python3` and points it at `http://127.0.0.1:8891`. The backend is a separate process and must be started separately. The backend host and port can be set with `ULTRA_SECURITY_HOST` and `ULTRA_SECURITY_PORT`; the bridge accepts a backend URL through `--server`.

```text
MCP client
  └─ ultra-security-mcp.json → ultra_security_mcp.py (MCP stdio)
                                 └─ HTTP → ultra_security_server.py
                                             ├─ tools.TOOL_REGISTRY
                                             ├─ core.executor
                                             ├─ core.process_manager
                                             ├─ core.telemetry
                                             └─ core.cache
```

The import chain is explicit in the source:

- `ultra_security_server.py` imports `CommandExecutor`, `Telemetry`, `SimpleCache`, and `ProcessManager` from `core/`, and imports `ToolCategory`, `ToolDefinition`, and `TOOL_REGISTRY` from `tools/`.
- `tools/__init__.py` re-exports the registry. `tools/registry.py` imports each category module and merges each module's `get_tools()` results into `TOOL_REGISTRY`.
- `ultra_security_mcp.py` imports neither `core` nor `tools`; it discovers the backend registry over `GET /api/tools/registry` and calls `POST /api/tools/<tool_name>`.

The bridge uses stderr for logging. Five tools have explicit typed MCP wrappers (`nmap_scan`, `ocsp_check`, `nslookup_dig`, `wafw00f_detection`, and `nikto_scan`). The other registry entries are registered as generic `**kwargs` proxies. This generic schema is a known bridge limitation; this document records it without changing the dispatch or schema behavior.

## Registry and execution status

The active registry currently contains **260 tool definitions** in **25 category modules/categories**:

| Definition type | Count | Current meaning |
|---|---:|---|
| CLI | 141 | Dispatched through `core.executor.CommandExecutor`; actual availability depends on local binaries and prerequisites. |
| Python | 119 | Three built-in utility handlers are implemented by the backend: `get_server_health`, `get_telemetry`, and `get_cache_stats`. The other 116 return `not_implemented` and perform no operation. |
| API | 0 | No current registry entries use API execution. |

`tools/registry.py` currently assembles these modules: `api_tools`, `cloud_tools`, `compliance_tools`, `container_tools`, `cryptography_tools`, `database_tools`, `devsecops_tools`, `email_security_tools`, `exploitation_tools`, `file_system_security_tools`, `forensics_tools`, `iot_security_tools`, `malware_analysis_tools`, `mobile_security_tools`, `network_tools`, `osint_tools`, `password_tools`, `physical_security_tools`, `post_exploitation_tools`, `reconnaissance_tools`, `social_engineering_tools`, `utility_tools`, `vulnerability_tools`, `web_tools`, and `wireless_security_tools`.

The backend's `run_tool()` dispatches CLI definitions to the executor, handles the three utility Python functions directly, and returns a placeholder `not_implemented` result for other Python definitions. It also returns `not_implemented` for API definitions if one is added. A readiness report checks registration and local CLI prerequisites; it does not execute scans.

## Backend API and core services

The Flask routes currently defined in `ultra_security_server.py` are:

| Route | Purpose |
|---|---|
| `GET /health` | Backend health, registry/readiness counts, telemetry, and cache statistics |
| `GET /api/tools/registry` | Registry metadata consumed by the MCP bridge |
| `POST /api/tools/<tool_name>` | Synchronous tool dispatch |
| `POST /api/tools/<tool_name>/async` | Submit a tool call to the background job manager |
| `GET /api/processes/status/<job_id>` | Read one background job's status and result |
| `GET /api/processes/list` | List background jobs |
| `GET /api/telemetry` | Read execution telemetry |
| `GET /api/cache/stats` | Read cache statistics |

`core/executor.py` builds a command from the registered template and executes it with `shell=False`, `stdin=DEVNULL`, and a timeout. `core/process_manager.py` uses a `ThreadPoolExecutor` to track background jobs. It does not provide a route that terminates a job, and its `terminate()` method only marks a job cancelled; it does not stop the running command. `core/telemetry.py` records tool execution results and recent errors. `core/cache.py` provides an in-memory cache and statistics, but `run_tool()` does not currently cache tool results.

## Migration proposal: what was implemented

| Earlier proposal | Current state |
|---|---|
| Separate HTTP backend and MCP stdio bridge | Implemented by `ultra_security_server.py` and `ultra_security_mcp.py`. |
| Versioned MCP launch manifest | Implemented in `ultra-security-mcp.json`; its bridge path is an absolute local path and must be adjusted on another machine. |
| Extract common runtime services into `core/` | Implemented: executor, process manager, telemetry, and cache modules exist and are imported by the backend. Cache result reuse and actual subprocess cancellation are not implemented. |
| Split the registry by tool category | Implemented: 25 category modules feed the active 260-entry registry. |
| Discover the registry dynamically in the bridge | Partly implemented: registry metadata is fetched at bridge startup, with five explicit typed wrappers and generic proxies for the rest. |
| Move the old monolithic definitions into the new registry | The active registry contains 260 entries. `server_legacy.py` and `tools_expansion.py` are absent from the current working tree, so neither holds current registry entries. |
| Full operational support for every registered entry | Not implemented: 116 Python entries are placeholders; CLI readiness depends on installed tools. |

The earlier sections that compared HexStrike internals, described `server.py` as the live entry point, proposed future migration steps, or listed starter-code files are historical and no longer describe this repository's current architecture.

## Current project tree

`ACTIVE` means imported or invoked by the current runtime entry points. `SUPPORT` means configuration or shared runtime code used by an active component. `NON-RUNTIME` means documentation, tests, or project metadata that the backend and bridge do not import. Generated files such as `.pyc` files and Git internals are omitted.

```text
ultra_security_tool/
├── .env.template — example environment settings to copy into `.env`; NON-RUNTIME
├── .gitignore — repository exclusions; NON-RUNTIME
├── README.md — project overview; NON-RUNTIME
├── requirements.txt — runtime dependency list; SUPPORT
├── ultra-security-mcp.json — MCP client launch configuration; SUPPORT
├── ultra_security_mcp.py — MCP stdio bridge and HTTP client; ACTIVE
├── ultra_security_server.py — Flask backend and tool dispatcher; ACTIVE
├── core/ — backend runtime services; ACTIVE
│   ├── __init__.py — exports core services; ACTIVE
│   ├── cache.py — in-memory cache implementation and stats; ACTIVE
│   ├── executor.py — CLI command construction and execution; ACTIVE
│   ├── process_manager.py — background job tracking; ACTIVE
│   └── telemetry.py — execution metrics and error history; ACTIVE
├── tools/ — registry and tool definitions; ACTIVE
│   ├── __init__.py — exports registry API; ACTIVE
│   ├── api_tools.py — API security definitions; ACTIVE
│   ├── cloud_tools.py — cloud security definitions; ACTIVE
│   ├── compliance_tools.py — compliance definitions; ACTIVE
│   ├── container_tools.py — container security definitions; ACTIVE
│   ├── cryptography_tools.py — cryptography definitions; ACTIVE
│   ├── database_tools.py — database security definitions; ACTIVE
│   ├── devsecops_tools.py — DevSecOps definitions; ACTIVE
│   ├── email_security_tools.py — email security definitions; ACTIVE
│   ├── exploitation_tools.py — exploitation definitions; ACTIVE
│   ├── file_system_security_tools.py — file system security definitions; ACTIVE
│   ├── forensics_tools.py — forensics definitions; ACTIVE
│   ├── iot_security_tools.py — IoT security definitions; ACTIVE
│   ├── malware_analysis_tools.py — malware analysis definitions; ACTIVE
│   ├── mobile_security_tools.py — mobile security definitions; ACTIVE
│   ├── network_tools.py — network security definitions; ACTIVE
│   ├── osint_tools.py — OSINT definitions; ACTIVE
│   ├── password_tools.py — password security definitions; ACTIVE
│   ├── physical_security_tools.py — physical security definitions; ACTIVE
│   ├── post_exploitation_tools.py — post-exploitation definitions; ACTIVE
│   ├── reconnaissance_tools.py — reconnaissance definitions; ACTIVE
│   ├── registry.py — imports categories and builds `TOOL_REGISTRY`; ACTIVE
│   ├── social_engineering_tools.py — social engineering definitions; ACTIVE
│   ├── types.py — `ToolCategory` and `ToolDefinition`; ACTIVE
│   ├── utility_tools.py — health, telemetry, and cache tool definitions; ACTIVE
│   ├── vulnerability_tools.py — vulnerability scanning definitions; ACTIVE
│   ├── web_tools.py — web security definitions; ACTIVE
│   └── wireless_security_tools.py — wireless security definitions; ACTIVE
├── docs/ — project documentation; NON-RUNTIME
│   ├── ARCHITECTURE_MIGRATION.md — current architecture and migration status; NON-RUNTIME
│   ├── CHANGELOG.md — change history; NON-RUNTIME
│   ├── CLAUDE_SETUP_GUIDE.md — setup guide; NON-RUNTIME
│   ├── COMPARISON_REPORT.md — comparison report; NON-RUNTIME
│   ├── PROJECT_SUMMARY.md — project summary; NON-RUNTIME
│   └── requirements.txt — documentation-era dependency list; NON-RUNTIME
└── tests/ — test and verification scripts, not runtime imports; NON-RUNTIME
    ├── server_test.py — server test script; NON-RUNTIME
    ├── smoke_test.py — smoke-check script; NON-RUNTIME
    ├── test_scanner.py — scanner test script; NON-RUNTIME
    ├── test_timeout.py — timeout test script; NON-RUNTIME
    └── verify_fixes.py — verification script; NON-RUNTIME
```
