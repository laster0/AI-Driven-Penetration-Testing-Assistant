"""
OSINT (Open Source Intelligence) Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of OSINT tool definitions"""
    tools = [
        ToolDefinition(
            name="theharvester_scan",
            description="theHarvester - E-mail, subdomain and people harvesting",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "source": {"type": "string", "default": "all"},
                    "limit": {"type": "integer", "default": 500}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="theHarvester -d {domain} -b {source} -l {limit}",
            tags=["osint", "harvesting", "reconnaissance"]
        ),
        ToolDefinition(
            name="recon_ng_scan",
            description="Recon-ng - Full-featured Web Reconnaissance framework",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "workspace": {"type": "string", "default": "default"},
                    "modules": {"type": "string", "default": ""},
                    "commands": {"type": "string", "default": ""}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="recon-ng -w {workspace} -m {modules} -c {commands}",
            tags=["osint", "framework", "reconnaissance"]
        ),
        ToolDefinition(
            name="maltego_scan",
            description="Maltego - Open source intelligence and link analysis",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "transforms": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="maltego_operations",
            tags=["osint", "link_analysis", "visualization"]
        ),
        ToolDefinition(
            name="shodan_search",
            description="Shodan search integration",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "filters": {"type": "string", "default": ""},
                    "limit": {"type": "integer", "default": 100}
                },
                "required": ["query"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="shodan_operations",
            tags=["osint", "search", "infrastructure"]
        ),
        ToolDefinition(
            name="censys_search",
            description="Censys search integration",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "index": {"type": "string", "default": "hosts"},
                    "fields": {"type": "string", "default": ""}
                },
                "required": ["query"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="censys_operations",
            tags=["osint", "search", "infrastructure"]
        ),
        ToolDefinition(
            name="spiderfoot_scan",
            description="SpiderFoot - OSINT automation tool",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "modules": {"type": "string", "default": ""},
                    "output_format": {"type": "string", "default": "json"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="sf -s {target} -m {modules} -o {output_format}",
            tags=["osint", "automation", "comprehensive"]
        ),
        ToolDefinition(
            name="sublist3r_scan",
            description="Sublist3r - Fast subdomains enumeration tool",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "engines": {"type": "string", "default": "all"},
                    "ports": {"type": "boolean", "default": False}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="sublist3r -d {domain} -e {engines} -p {ports}",
            tags=["osint", "subdomains", "enumeration"]
        ),
        ToolDefinition(
            name="amass_scan",
            description="Amass - In-depth attack surface mapping",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "mode": {"type": "string", "default": "passive"},
                    "output_dir": {"type": "string", "default": "/tmp/amass_output"}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="amass {mode} -d {domain} -dir {output_dir}",
            tags=["osint", "attack_surface", "mapping"]
        ),
        ToolDefinition(
            name="dnsrecon_scan",
            description="DNSRecon - DNS Enumeration Script",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "type": {"type": "string", "default": "std"},
                    "output_file": {"type": "string", "default": ""}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="dnsrecon -d {domain} -t {type} -j {output_file}",
            tags=["osint", "dns", "enumeration"]
        ),
        ToolDefinition(
            name="dnswalk_scan",
            description="dnswalk - DNS information gatherer",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "output_file": {"type": "string", "default": ""}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="dnswalk {domain} > {output_file}",
            tags=["osint", "dns", "walk"]
        ),
        ToolDefinition(
            name="whois_lookup",
            description="WHOIS domain and IP lookup",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "server": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="whois {target} {server}",
            tags=["osint", "whois", "lookup"]
        ),
        ToolDefinition(
            name="nslookup_dig",
            description="DNS lookup using dig",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "record_type": {"type": "string", "default": "ANY"},
                    "dns_server": {"type": "string", "default": ""}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="dig {domain} {record_type} @{dns_server}",
            tags=["osint", "dns", "lookup"]
        ),
        ToolDefinition(
            name="subfinder_scan",
            description="Subfinder - Passive subdomain discovery",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "sources": {"type": "string", "default": "all"},
                    "output": {"type": "string", "default": ""}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="subfinder -d {domain} -duc -sources {sources} -o {output}",
            timeout=120,
            tags=["osint", "subdomains", "passive"]
        ),
        ToolDefinition(
            name="assetfinder_scan",
            description="Assetfinder - Find domains and subdomains related to a target",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "subs_only": {"type": "boolean", "default": False}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="assetfinder --subs-only {subs_only} {domain}",
            tags=["osint", "subdomains", "discovery"]
        ),
        ToolDefinition(
            name="waybackurls_scan",
            description="Waybackurls - Fetch known URLs from Wayback Machine",
            category=ToolCategory.OSINT,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "no_subs": {"type": "boolean", "default": False}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="waybackurls {domain} {no_subs}",
            tags=["osint", "wayback", "urls"]
        )
    ]

    return tools
