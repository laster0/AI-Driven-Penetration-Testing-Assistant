#!/usr/bin/env python3
"""
Verify that all the critical fixes are in place
"""
import sys
import re

def check_stdin_devnull():
    """Check that stdin=subprocess.DEVNULL is in the subprocess calls"""
    print("Checking stdin=subprocess.DENULL in subprocess calls...", file=sys.stderr)
    
    with open("server.py", "r") as f:
        content = f.read()
    
    # Check the main _execute_cli_tool function
    if "stdin=subprocess.DEVNULL" in content:
        print("✓ stdin=subprocess.DEVNULL found in server.py", file=sys.stderr)
        return True
    else:
        print("✗ stdin=subprocess.DEVNULL NOT found in server.py", file=sys.stderr)
        return False

def check_default_timeout():
    """Check that DEFAULT_TOOL_TIMEOUT_SECONDS is defined"""
    print("\nChecking DEFAULT_TOOL_TIMEOUT_SECONDS constant...", file=sys.stderr)
    
    with open("server.py", "r") as f:
        content = f.read()
    
    if "DEFAULT_TOOL_TIMEOUT_SECONDS = 30" in content:
        print("✓ DEFAULT_TOOL_TIMEOUT_SECONDS = 30 found", file=sys.stderr)
        return True
    else:
        print("✗ DEFAULT_TOOL_TIMEOUT_SECONDS NOT found", file=sys.stderr)
        return False

def check_timeout_safety():
    """Check that timeout safety check is in place"""
    print("\nChecking timeout safety check...", file=sys.stderr)
    
    with open("server.py", "r") as f:
        content = f.read()
    
    if "timeout = tool.timeout if tool.timeout and tool.timeout > 0 else DEFAULT_TOOL_TIMEOUT_SECONDS" in content:
        print("✓ Timeout safety check found", file=sys.stderr)
        return True
    else:
        print("✗ Timeout safety check NOT found", file=sys.stderr)
        return False

def check_async_thread_pool():
    """Check that tool execution runs in thread pool"""
    print("\nChecking async thread pool execution...", file=sys.stderr)
    
    with open("server.py", "r") as f:
        content = f.read()
    
    if "loop.run_in_executor" in content:
        print("✓ Async thread pool execution found", file=sys.stderr)
        return True
    else:
        print("✗ Async thread pool execution NOT found", file=sys.stderr)
        return False

def check_openssl_encrypt_output_file():
    """Check that openssl_encrypt writes to file"""
    print("\nChecking openssl_encrypt output file approach...", file=sys.stderr)
    
    with open("tools/cryptography_tools.py", "r") as f:
        content = f.read()
    
    if "-out {input_file}.{operation}" in content:
        print("✓ openssl_encrypt writes to file", file=sys.stderr)
        return True
    else:
        print("✗ openssl_encrypt does NOT write to file", file=sys.stderr)
        return False

def check_optional_flag_helper():
    """Check that optional_flag helper exists"""
    print("\nChecking optional_flag helper...", file=sys.stderr)
    
    with open("server.py", "r") as f:
        content = f.read()
    
    if "def optional_flag(flag: str, value: str | None) -> list[str]:" in content:
        print("✓ optional_flag helper found", file=sys.stderr)
        return True
    else:
        print("✗ optional_flag helper NOT found", file=sys.stderr)
        return False

def check_server_version():
    """Check that server version was bumped"""
    print("\nChecking server version bump...", file=sys.stderr)
    
    with open("server.py", "r") as f:
        content = f.read()
    
    if '_server_version = "1.3.0"' in content:
        print("✓ Server version bumped to 1.3.0", file=sys.stderr)
        return True
    else:
        print("✗ Server version NOT bumped to 1.3.0", file=sys.stderr)
        return False

def check_command_builder_empty_params():
    """Check that command builder handles empty parameters"""
    print("\nChecking command builder empty parameter handling...", file=sys.stderr)
    
    with open("server.py", "r") as f:
        content = f.read()
    
    # Check for the regex patterns that handle empty params
    if "r'--?\\w[\\w-]*\\s+' + re.escape(placeholder)" in content:
        print("✓ Command builder empty parameter handling found", file=sys.stderr)
        return True
    else:
        print("✗ Command builder empty parameter handling NOT found", file=sys.stderr)
        return False

def main():
    print("="*60, file=sys.stderr)
    print("Verification of Round 5 Fixes", file=sys.stderr)
    print("="*60, file=sys.stderr)
    
    tests = [
        ("stdin=subprocess.DEVNULL", check_stdin_devnull),
        ("DEFAULT_TOOL_TIMEOUT_SECONDS", check_default_timeout),
        ("Timeout safety check", check_timeout_safety),
        ("Async thread pool execution", check_async_thread_pool),
        ("openssl_encrypt output file", check_openssl_encrypt_output_file),
        ("optional_flag helper", check_optional_flag_helper),
        ("Server version bump", check_server_version),
        ("Command builder empty params", check_command_builder_empty_params),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"ERROR: {test_name} raised exception: {e}", file=sys.stderr)
            results.append((test_name, False))
    
    # Print summary
    print("\n" + "="*60, file=sys.stderr)
    print("Verification Summary", file=sys.stderr)
    print("="*60, file=sys.stderr)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}", file=sys.stderr)
    
    print(f"\nTotal: {passed}/{total} checks passed", file=sys.stderr)
    
    if passed == total:
        print("All verification checks passed!", file=sys.stderr)
        sys.exit(0)
    else:
        print("Some verification checks failed!", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
