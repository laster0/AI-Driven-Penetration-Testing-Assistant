#!/usr/bin/env python3
"""
Test script to verify timeout and stdin fixes
"""
import subprocess
import json
import time

def test_openssl_encrypt_timeout():
    """Test that openssl_encrypt with no key times out instead of hanging"""
    print("Testing openssl_encrypt timeout behavior...", file=sys.stderr)
    
    # Create a test file
    with open("/tmp/certtest/test.txt", "w") as f:
        f.write("test data")
    
    # Build the MCP request
    request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "openssl_encrypt",
            "arguments": {
                "input_file": "/tmp/certtest/test.txt",
                "key": ""  # Empty key should cause timeout, not hang
            }
        }
    }
    
    try:
        proc = subprocess.Popen(
            ["python3", "server.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Send the request
        proc.stdin.write(json.dumps(request) + "\n")
        proc.stdin.flush()
        
        # Wait for response with timeout
        try:
            stdout, stderr = proc.communicate(timeout=35)  # 30s timeout + 5s buffer
            result = json.loads(stdout)
            
            if result.get("error"):
                print(f"Tool returned error (expected): {result['error']}", file=sys.stderr)
                return True
            elif result.get("result", {}).get("status") == "error":
                print(f"Tool execution failed as expected: {result['result']}", file=sys.stderr)
                return True
            else:
                print(f"ERROR: Tool should have failed but returned: {result}", file=sys.stderr)
                return False
                
        except subprocess.TimeoutExpired:
            proc.kill()
            print("ERROR: Server hung - timeout fix not working!", file=sys.stderr)
            return False
            
    except Exception as e:
        print(f"ERROR: Test failed with exception: {e}", file=sys.stderr)
        return False

def test_openssl_encrypt_with_key():
    """Test that openssl_encrypt with a key works and writes to file"""
    print("\nTesting openssl_encrypt with key...", file=sys.stderr)
    
    # Create a test file
    with open("/tmp/certtest/test.txt", "w") as f:
        f.write("test data")
    
    # Build the MCP request
    request = {
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/call",
        "params": {
            "name": "openssl_encrypt",
            "arguments": {
                "input_file": "/tmp/certtest/test.txt",
                "key": "mysecretkey123"
            }
        }
    }
    
    try:
        proc = subprocess.Popen(
            ["python3", "server.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Send the request
        proc.stdin.write(json.dumps(request) + "\n")
        proc.stdin.flush()
        
        # Wait for response
        stdout, stderr = proc.communicate(timeout=35)
        result = json.loads(stdout)
        
        if result.get("result", {}).get("status") == "success":
            print("✓ Encryption succeeded", file=sys.stderr)
            # Check if output file was created
            import os
            if os.path.exists("/tmp/certtest/test.txt.encrypt"):
                print("✓ Output file created: /tmp/certtest/test.txt.encrypt", file=sys.stderr)
                return True
            else:
                print("ERROR: Output file not created", file=sys.stderr)
                return False
        else:
            print(f"ERROR: Encryption failed: {result}", file=sys.stderr)
            return False
            
    except Exception as e:
        print(f"ERROR: Test failed with exception: {e}", file=sys.stderr)
        return False

if __name__ == "__main__":
    import sys
    test1 = test_openssl_encrypt_timeout()
    test2 = test_openssl_encrypt_with_key()
    
    if test1 and test2:
        print("\n✓ All timeout tests passed!", file=sys.stderr)
        sys.exit(0)
    else:
        print("\n✗ Some timeout tests failed!", file=sys.stderr)
        sys.exit(1)
