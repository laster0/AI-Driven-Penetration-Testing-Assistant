#!/usr/bin/env python3
"""
Smoke test script for Ultra Security MCP Server

This script performs basic sanity checks on server startup:
1. Verifies no Popen-style TypeError bugs exist in the code
2. Verifies no fake success placeholders (placeholder=true with status=success)
3. Tests stdout purity (no plain text output, only JSON-RPC)
4. Verifies server starts without errors
"""

import sys
import json
import subprocess
import time

def test_server_startup():
    """Test that the server starts without errors"""
    print("Testing server startup...", file=sys.stderr)
    try:
        # Start server and let it initialize
        proc = subprocess.Popen(
            ["python3", "server.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            stdin=subprocess.DEVNULL,
            text=True
        )

        # Wait a moment for startup
        time.sleep(2)

        # Get current state - server may exit if no client is connected
        # (MCP stdio servers exit when stdin is closed/no client)
        poll_result = proc.poll()
        stdout, stderr = proc.communicate(timeout=5)

        # Check stderr for "MCP stdio server ready" message
        if "MCP stdio server ready" in stderr:
            print("✓ Server startup test passed", file=sys.stderr)
            return True
        else:
            print(f"ERROR: Server did not print ready message", file=sys.stderr)
            print(f"STDERR last 500 chars: {stderr[-500:]}", file=sys.stderr)
            return False

    except Exception as e:
        print(f"ERROR: Server startup test failed: {e}", file=sys.stderr)
        return False


def test_stdout_purity():
    """Test that stdout contains only valid JSON-RPC (no plain text)"""
    print("\nTesting stdout purity...", file=sys.stderr)
    try:
        # Start server and capture stdout
        proc = subprocess.Popen(
            ["python3", "server.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            stdin=subprocess.DEVNULL,
            text=True
        )

        # Wait a moment for startup
        time.sleep(2)

        # Terminate the server
        proc.terminate()
        stdout, stderr = proc.communicate(timeout=5)

        # Check stdout is empty (server waits for client connection)
        if stdout.strip():
            print(f"ERROR: stdout is not empty - contains: {stdout[:200]}", file=sys.stderr)
            return False

        # Verify stderr contains logging (not stdout)
        if "Starting Ultra Security MCP Server" not in stderr:
            print(f"ERROR: Expected logging in stderr but not found", file=sys.stderr)
            return False

        print("✓ Stdout purity test passed (stdout is clean, logs in stderr)", file=sys.stderr)
        return True

    except Exception as e:
        print(f"ERROR: Stdout purity test failed: {e}", file=sys.stderr)
        return False


def test_no_popen_timeout_bug():
    """Test that Popen timeout bug is fixed by checking for TypeError in subprocess calls"""
    print("\nTesting for Popen timeout bug...", file=sys.stderr)
    # This is a code-level test - we check the source for the bug pattern
    try:
        with open("server.py", "r") as f:
            content = f.read()

        # Check for the bug pattern: Popen(..., timeout=...)
        if "Popen(" in content and "timeout=" in content:
            # Find the problematic pattern
            lines = content.split("\n")
            for i, line in enumerate(lines, 1):
                if "Popen(" in line and "timeout=" in line:
                    # Check if timeout is in Popen call (bug) or communicate() call (correct)
                    if "communicate(timeout=" not in line and line.count("timeout=") > 0:
                        print(f"ERROR: Found potential Popen timeout bug at line {i}: {line.strip()}", file=sys.stderr)
                        return False

        print("✓ Popen timeout bug check passed", file=sys.stderr)
        return True

    except Exception as e:
        print(f"ERROR: Popen timeout bug check failed: {e}", file=sys.stderr)
        return False


def test_no_fake_success_placeholders():
    """Test that no tool returns placeholder=true with status=success (forbidden combination)"""
    print("\nTesting for fake success placeholders...", file=sys.stderr)
    try:
        with open("server.py", "r") as f:
            content = f.read()

        # Check for the forbidden pattern: "status": "success" with "placeholder": True
        # This pattern should never exist in the codebase
        if '"status": "success"' in content and '"placeholder": True' in content:
            # Check if they appear together in the same return statement
            lines = content.split("\n")
            for i, line in enumerate(lines, 1):
                if '"status": "success"' in line or '"placeholder": True' in line:
                    # Check a small window around this line
                    window_start = max(0, i - 3)
                    window_end = min(len(lines), i + 4)
                    window = "\n".join(lines[window_start:window_end])
                    if '"status": "success"' in window and '"placeholder": True' in window:
                        print(f"ERROR: Found forbidden combination at line {i}: placeholder=true with status=success", file=sys.stderr)
                        print(f"Context:\n{window}", file=sys.stderr)
                        return False

        print("✓ No fake success placeholders found", file=sys.stderr)
        return True

    except Exception as e:
        print(f"ERROR: Fake success placeholder check failed: {e}", file=sys.stderr)
        return False


def main():
    """Run all smoke tests"""
    print("="*60, file=sys.stderr)
    print("Ultra Security MCP Server - Smoke Test", file=sys.stderr)
    print("="*60, file=sys.stderr)

    tests = [
        ("Popen timeout bug check", test_no_popen_timeout_bug),
        ("Fake success placeholder check", test_no_fake_success_placeholders),
        ("Stdout purity test", test_stdout_purity),
        ("Server startup test", test_server_startup),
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
    print("Smoke Test Summary", file=sys.stderr)
    print("="*60, file=sys.stderr)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}", file=sys.stderr)

    print(f"\nTotal: {passed}/{total} tests passed", file=sys.stderr)

    if passed == total:
        print("All smoke tests passed!", file=sys.stderr)
        sys.exit(0)
    else:
        print("Some smoke tests failed!", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
