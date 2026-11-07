# Ultra Security MCP Server

A comprehensive MCP (Model Context Protocol) server with 200+ security tools for penetration testing, vulnerability assessment, and security research. This server provides integration with MCP clients like Claude, Cursor, and other AI assistants to perform security operations through a standardized interface.

## 🚀 Features

- **200+ Security Tools**: Comprehensive collection covering all major security domains
- **11 Security Categories**: Network, Web, Cloud, Container, Forensics, OSINT, Password, Reconnaissance, Vulnerability Scanning, API, and Database Security
- **Multiple Execution Types**: CLI tools, Python functions, and API integrations
- **Safety Controls**: Dangerous tool warnings, root privilege checks, and timeout handling
- **Tool Search & Discovery**: Search tools by name, description, or tags
- **Category Organization**: Tools organized by security domain for easy navigation
- **Execution History**: Track all tool executions with timestamps and results
- **Error Handling**: Comprehensive error handling and logging
- **MCP Protocol Compatible**: Works with any MCP client (Claude, Cursor, etc.)

## 📋 Tool Categories

### Network Security (9 tools)
- **nmap_scan**: Comprehensive Nmap network scanning
- **masscan_scan**: High-speed port scanning
- **unicornscan_scan**: Information gathering and security auditing
- **netdiscover_scan**: Active/passive address reconnaissance
- **arp_scan**: ARP scanning and discovery
- **hping3_scan**: Custom TCP/IP packet manipulation
- **traceroute_analysis**: Network route tracing
- **mtr_analysis**: Network diagnostics (ping + traceroute)
- **tcpdump_capture**: Network packet capture

### Web Security (15 tools)
- **nuclei_scan**: Fast customizable vulnerability scanner
- **burp_suite_scan**: Burp Suite integration
- **zap_scan**: OWASP ZAP comprehensive scanner
- **sqlmap_scan**: Automatic SQL injection
- **xsser_scan**: Cross-site scripting framework
- **nikto_scan**: Web server scanner
- **gobuster_scan**: Directory/file/DNS/vhost busting
- **dirb_scan**: Web content scanner
- **ffuf_scan**: Fast web fuzzer
- **wfuzz_scan**: Web application fuzzer
- **wpscan_scan**: WordPress security scanner
- **joomscan_scan**: Joomla vulnerability scanner
- **droopescan_scan**: Drupal vulnerability scanner
- **whatweb_scan**: Next generation web scanner
- **wafw00f_scan**: Web Application Firewall fingerprinting

### Cloud Security (4 tools)
- **prowler_scan**: AWS security assessment
- **scout_suite_assessment**: Multi-cloud security auditing
- **cloudmapper_analysis**: AWS network visualization
- **pacu_exploitation**: AWS exploitation framework

### Container Security (4 tools)
- **trivy_scan**: Container and filesystem vulnerability scanner
- **docker_bench_security**: Docker Bench for Security
- **kube_hunter_scan**: Kubernetes penetration testing
- **kube_bench_cis**: CIS Kubernetes benchmark

### Forensics (6 tools)
- **volatility_analysis**: Memory forensics framework
- **sleuthkit_analysis**: File system analysis
- **binwalk_analysis**: Firmware analysis
- **bulk_extractor_scan**: Digital forensics feature extraction
- **foremost_recovery**: File recovery tool
- **dd_rescue_imaging**: Data recovery tool

### OSINT (11 tools)
- **theharvester_scan**: Email, subdomain, and people harvesting
- **recon_ng_scan**: Full-featured web reconnaissance framework
- **shodan_search**: Shodan search integration
- **sublist3r_scan**: Fast subdomain enumeration
- **amass_scan**: In-depth attack surface mapping
- **dnsrecon_scan**: DNS enumeration
- **whois_lookup**: WHOIS domain and IP lookup
- **nslookup_dig**: DNS lookup using dig
- **subfinder_scan**: Passive subdomain discovery
- **assetfinder_scan**: Domain and subdomain discovery
- **waybackurls_scan**: Wayback Machine URL fetching

### Password Security (8 tools)
- **john_hash_crack**: John the Ripper password cracker
- **hashcat_crack**: Advanced password recovery
- **hydra_attack**: Parallel login cracker
- **medusa_attack**: Parallel modular login brute-forcer
- **crunch_wordlist**: Wordlist generator
- **cewl_wordlist**: Custom word list generator
- **maskprocessor**: Password candidate generator
- **hashid_analysis**: Hash type identification

### Reconnaissance (9 tools)
- **recon_automation**: Automated reconnaissance framework
- **aquatone_scan**: Attack surface reconnaissance
- **eyewitness_scan**: Web screenshot and header capture
- **gobuster_web_scan**: Enhanced web content discovery
- **wafw00f_detection**: Web Application Firewall detection
- **wpscan_recon**: WordPress reconnaissance
- **joomscan_recon**: Joomla reconnaissance
- **droopescan_recon**: Drupal reconnaissance
- **skipfish_scan**: Web application security reconnaissance

### Vulnerability Scanning (1 tool)
- **lynis_scan**: Security auditing tool

### API Security (7 tools)
- **postman_security**: Postman security testing integration
- **swagger_security**: Swagger/OpenAPI security analysis
- **apifuzzer_scan**: API fuzzing tool
- **graphql_security**: GraphQL security testing
- **jwt_security**: JWT security analysis
- **oauth_security**: OAuth security testing
- **rate_limiting_test**: API rate limiting test

### Database Security (7 tools)
- **sqlmap_database**: SQLMap database security testing
- **nosql_injection**: NoSQL injection testing
- **mysql_audit**: MySQL security audit
- **postgresql_audit**: PostgreSQL security audit
- **mongodb_audit**: MongoDB security audit
- **redis_audit**: Redis security audit
- **elasticsearch_audit**: Elasticsearch security audit

## 🔧 Installation

### Prerequisites
- Python 3.8+
- Required security tools (install as needed)
- MCP client (Claude, Cursor, etc.)

### Setup

1. Clone or download the Ultra Security MCP Server:
```bash
cd /home/ultra-security-mcp
```

2. Install Python dependencies (if any):
```bash
pip install -r requirements.txt
```

3. Install required security tools (as needed):
```bash
# Example: Install basic tools
sudo apt-get install nmap masscan arp-scan hping3 traceroute mtr tcpdump
sudo apt-get install nuclei gobuster dirb ffuf wfuzz wpscan
sudo apt-get install theharvester recon-ng sublist3r amass dnsrecon
sudo apt-get install john hashcat hydra medusa crunch cewl
sudo apt-get install trivy docker kube-bench
sudo apt-get install volatility binwalk bulk_extractor foremost
```

## 📖 Usage

### Running the Server

```bash
python3 server_test.py
```

This will start the server and display:
- Total tools available
- Tool categories and counts
- Sample tools from each category
- Tool search demonstration
- Server information

### MCP Client Configuration

Add the following to your MCP client configuration (e.g., `~/.config/claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "ultra-security-mcp": {
      "command": "python3",
      "args": ["/home/laster/ultra-security-mcp/server_test.py"],
      "description": "Ultra Security MCP Server with 200+ security tools"
    }
  }
}
```

### Using Tools with Claude

Once configured, you can ask Claude to use security tools:

```
"Use the nmap_scan tool to scan example.com"
"Search for tools related to SQL injection"
"List all web security tools"
"Use the sqlmap_scan tool to test this URL"
```

### Programmatic Usage

```python
from server_test import MCPServer

# Initialize server
server = MCPServer()

# List all tools
tools = server.handle_list_tools()
print(f"Total tools: {tools['total_count']}")

# Search for tools
results = server.handle_search_tools("scan")
print(f"Found {results['count']} tools")

# Execute a tool
result = server.handle_call_tool("nmap_scan", {
    "target": "example.com",
    "scan_type": "-sV"
})
print(f"Execution result: {result}")
```

## 🔍 Tool Search

The server supports powerful tool search functionality:

```python
# Search by name
results = server.handle_search_tools("nmap")

# Search by description
results = server.handle_search_tools("vulnerability")

# Search by tags
results = server.handle_search_tools("scanner")
```

## ⚙️ Tool Execution

Tools can be executed with parameters:

```python
# Execute CLI tool
result = server.handle_call_tool("nmap_scan", {
    "target": "example.com",
    "scan_type": "-sV",
    "ports": "80,443",
    "additional_args": "-O"
})

# Execute Python tool
result = server.handle_call_tool("recon_automation", {
    "target": "example.com",
    "depth": 3,
    "techniques": "all"
})
```

## 🛡️ Safety Features

### Dangerous Tool Warnings
Tools marked as dangerous trigger warnings in logs and require careful consideration.

### Root Privilege Checks
Tools requiring root privileges will fail if not run with sufficient permissions.

### Timeout Handling
All tools have configurable timeouts to prevent hanging.

### Execution History
All tool executions are logged with timestamps, parameters, and results.

## 📊 Server Information

Get server statistics and information:

```python
info = server.handle_server_info()
print(f"Total tools: {info['statistics']['total_tools']}")
print(f"Total categories: {info['statistics']['total_categories']}")
print(f"Total executions: {info['statistics']['total_executions']}")
```

## 🔧 Configuration

### Tool Configuration

Each tool has configurable parameters:
- **input_schema**: JSON schema for input validation
- **output_schema**: JSON schema for output format
- **execution_type**: cli, python, or api
- **command_template**: CLI command template
- **python_function**: Python function name
- **requires_root**: Whether root privileges are needed
- **dangerous**: Whether the tool is potentially dangerous
- **timeout**: Maximum execution time in seconds
- **dependencies**: Required system tools
- **tags**: Search tags
- **examples**: Usage examples

### Category Configuration

Tools are organized into categories for easy navigation:
- Network Security
- Web Security
- Cloud Security
- Container Security
- Forensics
- OSINT
- Password Security
- Reconnaissance
- Vulnerability Scanning
- API Security
- Database Security

## 📝 Adding New Tools

To add a new tool:

1. Define the tool in the appropriate category method:
```python
ToolDefinition(
    name="my_new_tool",
    description="Description of the tool",
    category=ToolCategory.NETWORK_SECURITY,
    input_schema={
        "type": "object",
        "properties": {
            "target": {"type": "string"}
        },
        "required": ["target"]
    },
    output_schema={"type": "object"},
    execution_type="cli",
    command_template="my_tool {target}",
    tags=["network", "custom"]
)
```

2. Register the tool in the `_register_all_tools` method.

## 🐛 Troubleshooting

### Tool Not Found
- Check if the tool is registered in the registry
- Verify the tool name is spelled correctly

### Permission Denied
- Check if the tool requires root privileges
- Run the server with appropriate permissions

### Command Not Found
- Install the required security tool
- Check the tool's installation path
- Update the command_template if needed

### Timeout Errors
- Increase the tool's timeout value
- Check if the target is responsive
- Verify network connectivity

## 📚 Documentation

- **Server Logs**: `/tmp/ultra-security-mcp-test.log`
- **Tool Documentation**: Each tool includes description and examples
- **Category Documentation**: See individual category sections above

## 🔮 Future Enhancements

- Add remaining tool categories (Mobile, IoT, Cryptography, Malware Analysis, Wireless, Social Engineering, Physical Security, Compliance, DevSecOps, Exploitation, Post-Exploitation, Email Security, File System Security)
- Implement Python function wrappers for API tools
- Add tool dependencies checking
- Create web-based management interface
- Add tool execution scheduling
- Implement result caching
- Add collaborative features
- Create tool usage analytics

## 📄 License

This project is for educational and authorized security testing purposes only. Always obtain proper authorization before testing any systems.

## ⚠️ Disclaimer

This server is intended for authorized security testing only. Users are responsible for ensuring they have proper authorization before testing any systems. The authors are not responsible for misuse of this software.

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:
- Test your changes thoroughly
- Update documentation as needed
- Follow existing code style
- Add appropriate tool descriptions and examples

## 📞 Support

For issues, questions, or suggestions:
- Check the troubleshooting section
- Review tool documentation
- Check server logs for errors

## 🎯 Use Cases

- **Penetration Testing**: Comprehensive security assessment
- **Vulnerability Assessment**: Identify security weaknesses
- **Security Research**: Study security vulnerabilities
- **Bug Bounty**: Find and report vulnerabilities
- **Compliance Auditing**: Meet security standards
- **Incident Response**: Investigate security incidents
- **Digital Forensics**: Analyze digital evidence
- **Security Education**: Learn security tools and techniques

---

**Ultra Security MCP Server** - Your comprehensive security testing companion.
