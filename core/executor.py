"""
Command executor for Ultra Security — subprocess execution with proper error handling,
stdin protection, and timeout enforcement.
"""

import logging
import os
import re
import shlex
import subprocess
import time
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

# Default timeout for all tool executions (can be overridden per-tool)
DEFAULT_TOOL_TIMEOUT_SECONDS = 30


def optional_flag(flag: str, value: Optional[str]) -> List[str]:
    """Returns [] if value is falsy, else [flag, value] as separate argv tokens.

    This is a shared helper for command building to avoid repeating the pattern
    of checking if an optional parameter is empty before adding its flag.
    """
    return [flag, value] if value else []


# Mapping of human-readable operation names to correct CLI flags
_OPENSSL_ENC_OP_MAP = {"encrypt": "-e", "decrypt": "-d"}


def build_command_from_template(
    command_template: str,
    parameters: Dict[str, Any],
    tool_name: str = "",
) -> str:
    """Build a CLI command string from a template and parameters, safely
    handling empty optional values.

    The naive approach of ``template.replace("{key}", value)`` breaks when
    *value* is an empty string because it leaves behind:
      - bare flags with no argument  (``-issuer  -cert …``)
      - trailing delimiters          (``dig … @``)
      - empty key=value pairs        (``--technique=``)
      - redundant whitespace

    This helper:
      1.  Identifies which parameters have empty/blank values.
      2.  BEFORE substitution, strips any ``flag {placeholder}`` or
          ``prefix{placeholder}`` fragments for those empty params from
          the template — so they never appear in the final command.
      3.  Substitutes remaining (non-empty) parameters normally.
      4.  For ``openssl enc``: maps operation names (encrypt/decrypt) to
          the correct single-letter flag (-e/-d).
      5.  Cleans up any residual whitespace.
    """
    command = command_template

    # Determine which params are empty
    empty_params = set()
    non_empty_params = {}
    for key, value in parameters.items():
        str_val = str(value).strip()
        if str_val == "":
            empty_params.add(key)
        else:
            non_empty_params[key] = str(value)

    # ── Step 1: pre-substitution removal of empty-param fragments ──
    #
    # For each empty parameter, remove patterns in the template like:
    #   -flag {key}          → flag expecting a value (e.g. "-issuer {issuer_certificate}")
    #   --flag {key}         → long flag variant
    #   --flag={key}         → long flag with = (e.g. "--technique={technique}")
    #   prefix{key}          → prefix glued to placeholder (e.g. "@{dns_server}")
    #   {key}                → standalone positional (e.g. "{additional_args}")
    #   > {key}              → redirection to file

    for key in empty_params:
        placeholder = "{" + key + "}"
        if placeholder not in command:
            continue

        # Pattern: --flag={placeholder} or -flag={placeholder}
        command = re.sub(
            r'--?\w[\w-]*=' + re.escape(placeholder),
            '', command
        )

        # Pattern: -flag {placeholder}  or  --flag {placeholder}
        # (flag followed by whitespace then this placeholder)
        command = re.sub(
            r'--?\w[\w-]*\s+' + re.escape(placeholder),
            '', command
        )

        # Pattern: prefix{placeholder}  (e.g. @{dns_server}, >{output_file})
        # Only match a single non-whitespace prefix character
        command = re.sub(
            r'\S' + re.escape(placeholder),
            '', command
        )

        # Pattern: > {placeholder}  (redirection with space)
        command = re.sub(
            r'>\s+' + re.escape(placeholder),
            '', command
        )

        # Pattern: standalone {placeholder} (positional arg, e.g. {additional_args})
        command = command.replace(placeholder, '')

    # ── Step 2: substitute non-empty parameters ──
    for key, value in non_empty_params.items():
        placeholder = "{" + key + "}"
        if placeholder in command:
            command = command.replace(placeholder, value)

    # Also strip any remaining un-supplied placeholders (parameters that
    # weren't in the dict at all).  Apply the same flag-aware removal that
    # empty_params got above so we don't leave bare flags behind.
    remaining = set(re.findall(r'\{([a-zA-Z_][a-zA-Z0-9_]*)\}', command))
    for key in remaining:
        placeholder = "{" + key + "}"
        # --flag={placeholder} or -flag={placeholder}
        command = re.sub(
            r'--?\w[\w-]*=' + re.escape(placeholder),
            '', command
        )
        # -flag {placeholder} or --flag {placeholder}
        command = re.sub(
            r'--?\w[\w-]*\s+' + re.escape(placeholder),
            '', command
        )
        # prefix{placeholder} (e.g. @{dns_server})
        command = re.sub(
            r'\S' + re.escape(placeholder),
            '', command
        )
        # > {placeholder}
        command = re.sub(
            r'>\s+' + re.escape(placeholder),
            '', command
        )
        # standalone {placeholder}
        command = command.replace(placeholder, '')

    # ── Step 3: tool-specific value mapping ──
    # openssl enc: map the raw operation name to the correct flag
    if tool_name == "openssl_encrypt":
        for human_name, cli_flag in _OPENSSL_ENC_OP_MAP.items():
            command = command.replace(f"-{human_name}", cli_flag)

    # ── Step 4: collapse whitespace and return ──
    command = re.sub(r'  +', ' ', command).strip()

    return command


class CommandExecutor:
    """Execute security tools with proper error handling and monitoring"""

    def __init__(self, timeout: int = DEFAULT_TOOL_TIMEOUT_SECONDS):
        self.default_timeout = timeout

    def execute_cli(self, command_template: str, parameters: Dict[str, Any],
                   tool_name: str = "", timeout: Optional[int] = None) -> Dict[str, Any]:
        """Execute a CLI tool from a command template with parameters"""
        # Build command from template using the shared helper that handles
        # empty optional parameters, openssl flag mapping, etc.
        command = build_command_from_template(
            command_template, parameters, tool_name=tool_name
        )

        logger.info(f"Executing CLI command: {command}")

        # Ensure timeout is never None or 0 - use default as safety net
        exec_timeout = timeout if timeout and timeout > 0 else self.default_timeout

        # Non-negotiable #6: never use shell — split command into argv list
        argv = shlex.split(command)

        try:
            process = subprocess.Popen(
                argv,
                shell=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                stdin=subprocess.DEVNULL,  # Critical: never let tools wait on stdin
                text=True
            )

            stdout, stderr = process.communicate(timeout=exec_timeout)

            result = {
                "stdout": stdout,
                "stderr": stderr,
                "return_code": process.returncode,
                "command": command
            }

            if process.returncode != 0:
                result["status"] = "error"
                result["message"] = f"Command failed with return code {process.returncode}"
            else:
                result["status"] = "success"

            return result

        except subprocess.TimeoutExpired:
            process.kill()
            stdout, stderr = process.communicate()
            return {
                "status": "error",
                "message": f"Tool execution timed out after {exec_timeout} seconds",
                "timeout": exec_timeout,
                "stdout": stdout,
                "stderr": stderr
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"CLI execution failed: {str(e)}"
            }
