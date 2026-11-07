# 🔗 Claude Desktop Setup Guide for Ultra Security MCP Server

## 📋 Prerequisites

1. **Claude Desktop App** - Installed and running
2. **Python 3.8+** - Required for the MCP server
3. **Ultra Security MCP Server** - Located in `/home/laster/Desktop/Graduation_project/`

## ⚙️ Configuration

### Configuration File Location
```
/home/laster/.config/claude/claude_desktop_config.json
```

### Configuration Content
```json
{
  "mcpServers": {
    "ultra-security-mcp": {
      "command": "python3",
      "args": [
        "/home/laster/Desktop/Graduation_project/server_test.py"
      ],
      "description": "Ultra Security MCP Server with 81+ security tools for penetration testing, vulnerability assessment, and security research. Organized into 11 categories: Network Security, Web Security, Cloud Security, Container Security, Forensics, OSINT, Password Security, Reconnaissance, Vulnerability Scanning, API Security, and Database Security."
    }
  }
}
```

## 🚀 Setup Steps

### 1. Verify Configuration File
```bash
cat ~/.config/claude/claude_desktop_config.json
```

### 2. Verify Server File Exists
```bash
ls -lh /home/laster/Desktop/Graduation_project/server_test.py
```

### 3. Test Server Independently
```bash
cd /home/laster/Desktop/Graduation_project
python3 server_test.py
```

### 4. Restart Claude Desktop
- **Option A**: Close and reopen Claude Desktop
- **Option B**: Use Claude's restart MCP servers feature
- **Option C**: Restart your computer

## 📱 Using with Claude Desktop

### 1. Start Claude Desktop
Launch the Claude Desktop application on your system.

### 2. Verify MCP Connection
In Claude Desktop, you should see:
- **MCP Servers section** in settings
- **ultra-security-mcp** listed as connected
- Status indicator showing "Connected"

### 3. Test the Connection
Ask Claude:
```
"List all available security tools"
```

Expected response:
- Claude should list all 81 security tools
- Tools should be organized by category
- Each tool should have a description

### 4. Test Tool Execution
Ask Claude:
```
"Use the nmap_scan tool to scan example.com with version detection"
```

Expected response:
- Claude should execute the nmap_scan tool
- Provide the scan results
- Show execution details

## 🎯 Example Claude Conversations

### Basic Tool Discovery
```
You: What security tools do you have available?
Claude: I have access to 81 security tools organized into 11 categories:
    - Network Security (9 tools): nmap_scan, masscan_scan, etc.
    - Web Security (15 tools): nuclei_scan, burp_suite_scan, etc.
    - Cloud Security (4 tools): prowler_scan, scout_suite_assessment, etc.
    ... [continues with all categories]
```

### Specific Tool Usage
```
You: Use the nuclei_scan tool to scan https://example.com for high-severity vulnerabilities
Claude: I'll use the nuclei_scan tool to scan https://example.com for high-severity vulnerabilities.
    [Executes tool and provides results]
```

### Tool Search
```
You: Search for tools related to SQL injection
Claude: Found 2 tools related to SQL injection:
    - sqlmap_scan: Automatic SQL injection tool
    - sqlmap_database: SQLMap database security testing
```

### Category-Based Exploration
```
You: Show me all OSINT tools
Claude: Here are the 11 OSINT tools available:
    - theharvester_scan: Email, subdomain and people harvesting
    - recon_ng_scan: Full-featured web reconnaissance framework
    - shodan_search: Shodan search integration
    ... [continues with all OSINT tools]
```

## 🔍 Troubleshooting

### Issue: MCP Server Not Connecting

**Symptoms:**
- Claude doesn't show the ultra-security-mcp server
- MCP connection fails

**Solutions:**
1. Check configuration file path:
   ```bash
   cat ~/.config/claude/claude_desktop_config.json
   ```

2. Verify server file exists:
   ```bash
   ls -lh /home/laster/Desktop/Graduation_project/server_test.py
   ```

3. Test server independently:
   ```bash
   cd /home/laster/Desktop/Graduation_project
   python3 server_test.py
   ```

4. Check Python installation:
   ```bash
   python3 --version
   ```

5. Restart Claude Desktop completely

### Issue: Tools Not Working

**Symptoms:**
- Claude can't find tools
- Tool execution fails

**Solutions:**
1. Verify server is running correctly
2. Check server logs:
   ```bash
   cat /tmp/ultra-security-mcp-test.log
   ```

3. Test specific tool manually:
   ```bash
   cd /home/laster/Desktop/Graduation_project
   python3 -c "from server_test import MCPServer; server = MCPServer(); print(server.handle_list_tools())"
   ```

### Issue: Permission Denied

**Symptoms:**
- Server fails to start
- Permission errors in logs

**Solutions:**
1. Check file permissions:
   ```bash
   chmod +x /home/laster/Desktop/Graduation_project/server_test.py
   ```

2. Verify directory permissions:
   ```bash
   ls -la /home/laster/Desktop/Graduation_project/
   ```

### Issue: Claude Doesn't Recognize MCP

**Symptoms:**
- Claude doesn't show MCP servers
- Settings show no MCP configuration

**Solutions:**
1. Verify Claude Desktop version supports MCP
2. Check Claude Desktop documentation for MCP setup
3. Ensure configuration file is in correct location
4. Try using absolute paths in configuration

## 📊 Verification Checklist

Use this checklist to verify your setup:

- [ ] Configuration file exists at `~/.config/claude/claude_desktop_config.json`
- [ ] Configuration file contains valid JSON
- [ ] Server file exists at `/home/laster/Desktop/Graduation_project/server_test.py`
- [ ] Server file is executable
- [ ] Python 3 is installed and accessible
- [ ] Server runs independently without errors
- [ ] Claude Desktop is restarted after configuration
- [ ] Claude Desktop shows ultra-security-mcp as connected
- [ ] Claude can list available tools
- [ ] Claude can execute tools successfully

## 🎓 Learning Path for Graduation Project

### Step 1: Basic Tool Discovery
- Ask Claude to list all tools
- Explore different categories
- Understand tool descriptions

### Step 2: Tool Execution
- Execute simple tools (nmap_scan, gobuster_scan)
- Understand input parameters
- Review output formats

### Step 3: Advanced Usage
- Use tool search functionality
- Execute complex tools (sqlmap_scan, nuclei_scan)
- Chain multiple tools together

### Step 4: Integration Testing
- Test against authorized targets
- Verify tool outputs
- Document findings

### Step 5: Presentation Preparation
- Demonstrate tool capabilities
- Show tool organization
- Explain architecture and safety features

## 📝 Example Presentation Script

```
"Ladies and gentlemen, I'd like to demonstrate my Ultra Security MCP Server project.

This is a comprehensive security tool integration that provides 81 security tools
organized into 11 categories, accessible through the MCP protocol for AI assistants like Claude.

Let me show you the available tools...

[Ask Claude to list tools]

As you can see, I have tools for network security, web security, cloud security, 
container security, forensics, OSINT, password security, reconnaissance, 
vulnerability scanning, API security, and database security.

Let me demonstrate a simple network scan...

[Execute nmap_scan on example.com]

The server features comprehensive safety controls, execution tracking, and detailed
logging. It's designed for authorized security testing and educational purposes.

This project demonstrates my skills in:
- MCP protocol implementation
- Security tool integration
- System architecture design
- Safety engineering
- API development
- Documentation and technical writing"
```

## 🔧 Advanced Configuration

### Adding Custom Tool Paths
If you move the project, update the configuration:
```json
{
  "mcpServers": {
    "ultra-security-mcp": {
      "command": "python3",
      "args": [
        "/new/path/to/server_test.py"
      ],
      "description": "Ultra Security MCP Server..."
    }
  }
}
```

### Adding Multiple MCP Servers
You can add other MCP servers alongside ultra-security-mcp:
```json
{
  "mcpServers": {
    "ultra-security-mcp": {
      "command": "python3",
      "args": ["/home/laster/Desktop/Graduation_project/server_test.py"],
      "description": "Ultra Security MCP Server..."
    },
    "other-mcp-server": {
      "command": "node",
      "args": ["/path/to/other-server.js"],
      "description": "Other MCP Server..."
    }
  }
}
```

## 📚 Additional Resources

- **Claude Desktop Documentation**: Check Claude's official MCP setup guide
- **MCP Protocol Specification**: Learn about the Model Context Protocol
- **Project README**: `/home/laster/Desktop/Graduation_project/README.md`
- **Comparison Report**: `/home/laster/Desktop/Graduation_project/COMPARISON_REPORT.md`

## 🎯 Success Indicators

You'll know the setup is successful when:

1. ✅ Claude Desktop shows ultra-security-mcp in MCP servers
2. ✅ Claude can list all 81 security tools
3. ✅ Claude can execute tools successfully
4. ✅ Tool execution returns proper results
5. ✅ Server logs show successful operations
6. ✅ You can demonstrate the system for your graduation project

---

**Configuration File**: `~/.config/claude/claude_desktop_config.json`
**Server Location**: `/home/laster/Desktop/Graduation_project/server_test.py`
**Project Documentation**: `/home/laster/Desktop/Graduation_project/`

**Last Updated**: September 27, 2026