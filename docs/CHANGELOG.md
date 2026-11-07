# Changelog

All notable changes to the Ultra Security MCP Server will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-10-04

### Added
- **Two-process architecture**: Separated the system into an HTTP backend (`ultra_security_server.py`) and an MCP stdio bridge (`ultra_security_mcp.py`). This structural split prevents the stdout-corruption bug class by ensuring the MCP bridge never logs to stdout.
- **Process management**: Added `ProcessManager` for background execution of long-running tools with job tracking (`list_active_processes`, `get_process_status`, `terminate_process`).
- **Modular core modules**: Extracted core functionality into `core/` directory:
  - `core/executor.py` - Subprocess execution with stdin protection and timeout enforcement
  - `core/telemetry.py` - Execution metrics and system health tracking
  - `core/cache.py` - LRU cache for tool output
  - `core/process_manager.py` - Background job management
- **Modular tool registry**: Extracted tool definitions into `tools/` directory for better maintainability
- **MCP registration manifest**: Added `ultra-security-mcp.json` for reproducible Claude Desktop configuration
- **Environment template**: Added `.env.template` documenting required configuration without secrets
- **Flask HTTP backend**: New HTTP API with endpoints:
  - `/health` - Server health status
  - `/api/tools/registry` - Dynamic tool discovery
  - `/api/tools/<name>` - Synchronous tool execution
  - `/api/tools/<name>/async` - Asynchronous tool execution
  - `/api/processes/list` - List background jobs
  - `/api/processes/status/<job_id>` - Get job status
  - `/api/telemetry` - Execution metrics
  - `/api/cache/stats` - Cache statistics
- **Typed MCP tools**: Added explicit, fully-typed wrappers for commonly used tools (`nmap_scan`, `ocsp_check`, `nslookup_dig`, `wafw00f_detection`, `nikto_scan`) in the MCP bridge for better LLM guidance
- **Dynamic tool registration**: MCP bridge automatically discovers and registers all backend tools at startup, avoiding manual wrapper maintenance

### Changed
- **Breaking: Architecture migration**: Single-process stdio server replaced with two-process (HTTP backend + MCP bridge) architecture. This is a major version bump per semver due to the structural change.
- **Breaking: Server entry point**: The primary entry point is now `ultra_security_server.py` (HTTP backend) instead of a single stdio process. Claude Desktop configuration must point to `ultra_security_mcp.py`.
- **Renamed `server.py` to `server_legacy.py`**: Legacy single-process server preserved for reference and rollback capability
- **Enhanced error safety**: All subprocess calls now use `stdin=subprocess.DEVNULL` to prevent interactive-prompt hangs
- **Improved timeout handling**: Hard timeout enforcement on every subprocess call via the refactored `CommandExecutor`
- **Better optional parameter handling**: The `optional_flag()` helper and `build_command_from_template()` handle empty optional parameters correctly, avoiding malformed commands with bare trailing flags
- **Expanded dependencies**: Added `flask>=2.0.0`, `requests>=2.25.0`, `python-dotenv>=0.19.0` to requirements.txt

### Security
- **Structural stdout protection**: The two-process architecture makes stdout-corruption of the MCP protocol structurally impossible. The backend can log anywhere safely, while the bridge logs only to stderr.
- **Non-blocking health checks**: `/health` endpoint remains responsive even during long-running tool executions
- **Process isolation**: Tool execution happens in the backend process, isolated from the MCP protocol layer

### Migration Notes
- See `docs/ARCHITECTURE_MIGRATION.md` for detailed migration documentation and rationale
- The legacy `server_legacy.py` is preserved for reference but should not be used in production after verification
- All non-negotiable requirements verified:
  - `stdin=subprocess.DEVNULL` on every subprocess call
  - Hard timeout on every subprocess call
  - `optional_flag()` helper used for optional CLI parameters
  - 3-state tool status (available/stub/missing_binary)
  - Structured `last_errors` in health/telemetry output
  - No `shell=True` anywhere
  - Non-blocking health checks
  - Version bumped to 2.0.0

## [1.2.0] - 2026-09-30

### Fixed
- **Critical**: Fixed systemic placeholder tool bug - All Python/API tools that were returning fake `"status": "success"` with `"placeholder": true` now return `"status": "not_implemented"` with clear error messages. This prevents silent failures where tools appeared to succeed but did nothing.
- **Fixed `nslookup_dig`**: Empty `dns_server` parameter no longer produces broken command with trailing `@`. Command builder now strips the trailing `@` when dns_server is empty.
- **Fixed tool availability detection**: `_check_tool_availability()` now returns three states: `"available"` (binary present and implementation real), `"missing_binary"` (binary not in PATH), and `"stub"` (implementation is a placeholder). This makes `get_server_health` trustworthy again.

### Changed
- **Bumped version to 1.2.0** (from 1.1.0)
- **Enhanced `get_server_health`**: Now distinguishes between available tools, stubs (not implemented), and missing binaries. Added `tool_status_summary` with counts for each state. Category stats now show available/stubs/missing_binary breakdown.
- **Enhanced telemetry tracking**: `not_implemented` status is now tracked separately in error history with clear labeling.
- **Added regression test**: Smoke test now checks for forbidden combination of `"placeholder": true` with `"status": "success"` to prevent fake success responses from shipping again.

### Security
- **Trustworthiness fix**: Tools can no longer fake success. Any unimplemented tool now clearly reports `"status": "not_implemented"` instead of misleading success messages. This is critical for security assessments where false confidence in results could lead to missed vulnerabilities.

### Audit Results
- **Placeholder tools identified**: 47 tools with `execution_type="python"` (excluding 3 implemented diagnostic tools) are currently stubs and return `not_implemented`
- **API tools identified**: All tools with `execution_type="api"` are currently stubs and return `not_implemented`
- **Total stub count**: ~50 tools (exact count varies by tool registration)
- **CLI tools**: All properly implemented with real command execution

## [1.1.0] - 2026-09-30

### Added
- **Deep health reporting**: `get_server_health` now returns comprehensive diagnostics:
  - Per-tool availability map (checks if CLI binaries are in PATH)
  - Category coverage stats (available/total per category)
  - Live system metrics (CPU%, memory%, disk%, network I/O) via psutil
  - Execution telemetry (commands executed, success rate, average execution time)
  - Cache statistics (hit rate, size, evictions)
  - Structured error history (last 10 errors with tool, message, timestamp, traceback)
- **New diagnostic tools**:
  - `get_telemetry` - Detailed execution telemetry and success metrics
  - `get_cache_stats` - Cache performance statistics
- **Execution telemetry tracking**: Global tracking of all tool executions with success/failure counts and timing
- **Error history tracking**: Structured error storage with last 10 errors for debugging
- **Simple LRU cache**: For idempotent lookups with hit/miss/eviction tracking
- **Tool availability checking**: Pre-execution checks for CLI binary availability with graceful error messages
- **Graceful degradation**: Clear structured errors when required binaries are missing

### Fixed
- **Critical**: Fixed `subprocess.Popen()` timeout bug - `timeout` kwarg was passed to `Popen.__init__()` but belongs to `communicate(timeout=X)`. This was causing "Popen.__init__() got an unexpected keyword argument 'timeout'" errors on all CLI tool executions.
- **Critical**: Fixed stdout corruption bug - Claude Desktop config was pointing to `server_test.py` (which prints to stdout) instead of `server.py`. Updated config to use correct production server.
- **Fixed `server_test.py`**: Now requires `--demo` flag to run demonstration mode; all output goes to stderr; exits with error if run without flag to prevent accidental stdout pollution.

### Changed
- **Bumped version to 1.1.0** (from 1.0.0)
- **Enhanced logging discipline**: Added startup assertion that all logging goes to stderr to prevent regression of stdout corruption
- **Added startup log**: Version number and logging verification logged to stderr on startup
- **Added psutil dependency**: For system metrics (CPU, memory, disk, network I/O)
- **Updated Claude Desktop config**: Description updated to reflect 258 tools (added health/telemetry/cache tools)

### Security
- **Added binary availability checks**: Tools now fail fast with clear messages if required CLI binaries are not in PATH, preventing silent failures
- **Added structured error tracking**: Errors are now captured with tool name, message, timestamp, and traceback for better security audit trails

## [1.0.0] - 2026-09-27

### Added
- Initial release with 257 security tools across 24 categories
- Tool categories: Network Security, Web Security, Cloud Security, Container Security, Mobile Security, IoT Security, Cryptography, Forensics, OSINT, Malware Analysis, Wireless Security, Social Engineering, Physical Security, Compliance, DevSecOps, Exploitation, Post-Exploitation, Password Security, Reconnaissance, Vulnerability Scanning, Database Security, API Security, Email Security, File System Security
- Basic health check tool (`get_server_health`)
- MCP stdio transport support
- Tool execution with timeout support
- Execution history tracking
