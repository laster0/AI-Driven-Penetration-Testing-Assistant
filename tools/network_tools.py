"""
Network Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of network security tool definitions"""
    tools = [
        ToolDefinition(
            name="nmap_scan",
            description="Execute comprehensive Nmap network scan with various scan types",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string", "description": "Target IP or hostname"},
                    "scan_type": {"type": "string", "default": "-sV", "description": "Scan type"},
                    "ports": {"type": "string", "default": "", "description": "Port range"},
                    "additional_args": {"type": "string", "default": "", "description": "Additional Nmap arguments"}
                },
                "required": ["target"]
            },
            output_schema={
                "type": "object",
                "properties": {
                    "result": {"type": "object"},
                    "scan_id": {"type": "string"},
                    "timestamp": {"type": "string"}
                }
            },
            execution_type="cli",
            command_template="nmap {scan_type} -p {ports} {additional_args} {target}",
            tags=["network", "port_scan", "reconnaissance"]
        ),
        ToolDefinition(
            name="masscan_scan",
            description="High-speed port scanner using Masscan",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "ports": {"type": "string", "default": "1-65535"},
                    "rate": {"type": "string", "default": "1000"},
                    "additional_args": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="masscan {target} -p{ports} --rate {rate} {additional_args}",
            tags=["network", "port_scan", "high_speed"]
        ),
        ToolDefinition(
            name="unicornscan_scan",
            description="Unicornscan - Information gathering and security auditing tool",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "mode": {"type": "string", "default": "tcp"},
                    "ports": {"type": "string", "default": "1-65535"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="unicornscan -m {mode} -p {ports} {target}",
            tags=["network", "port_scan"]
        ),
        ToolDefinition(
            name="netdiscover_scan",
            description="Netdiscover - Active/passive address reconnaissance tool",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string", "default": "eth0"},
                    "mode": {"type": "string", "default": "-P"},
                    "range": {"type": "string", "default": ""}
                },
                "required": ["interface"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="netdiscover -i {interface} {mode} {range}",
            tags=["network", "discovery", "arp"]
        ),
        ToolDefinition(
            name="arp_scan",
            description="ARP scanning using arp-scan",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string", "default": "eth0"},
                    "local_network": {"type": "boolean", "default": True}
                },
                "required": ["interface"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="arp-scan -I {interface} --localnet",
            tags=["network", "arp", "discovery"]
        ),
        ToolDefinition(
            name="hping3_scan",
            description="hping3 - Network tool for custom TCP/IP packets",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "mode": {"type": "string", "default": "-S"},
                    "count": {"type": "string", "default": "1"},
                    "additional_args": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="hping3 {mode} -c {count} {additional_args} {target}",
            dangerous=True,
            tags=["network", "packet", "custom"]
        ),
        ToolDefinition(
            name="scapy_network_analysis",
            description="Network packet manipulation and analysis using Scapy",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "operation": {"type": "string", "default": "scan"},
                    "packet_type": {"type": "string", "default": "TCP"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="scapy_operations",
            tags=["network", "packet", "python"]
        ),
        ToolDefinition(
            name="traceroute_analysis",
            description="Network route tracing and analysis",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "max_hops": {"type": "integer", "default": 30},
                    "method": {"type": "string", "default": "icmp"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="traceroute -m {max_hops} {target}",
            tags=["network", "routing", "analysis"]
        ),
        ToolDefinition(
            name="mtr_analysis",
            description="MTR - Network diagnostic tool combining ping and traceroute",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "count": {"type": "integer", "default": 10},
                    "report_mode": {"type": "boolean", "default": False}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="mtr -r -c {count} {target}" if "{report_mode}" else "mtr -c {count} {target}",
            tags=["network", "diagnostic", "routing"]
        ),
        ToolDefinition(
            name="tcpdump_capture",
            description="Network packet capture using tcpdump",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string", "default": "eth0"},
                    "filter": {"type": "string", "default": ""},
                    "count": {"type": "integer", "default": 100},
                    "output_file": {"type": "string", "default": ""}
                },
                "required": ["interface"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="tcpdump -i {interface} -c {count} {filter} {output_file}",
            requires_root=True,
            tags=["network", "packet", "capture"]
        ),
        ToolDefinition(
            name="zenmap_scan",
            description="Zenmap - Nmap GUI frontend integration",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "profile": {"type": "string", "default": "Quick scan"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="zenmap -p {profile} {target}",
            tags=["network", "nmap", "gui"]
        ),
        ToolDefinition(
            name="netsniff_scan",
            description="NetSniff - Network sniffer and analyzer",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string", "default": "eth0"},
                    "filter": {"type": "string", "default": ""}
                },
                "required": ["interface"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="netsniff -i {interface} {filter}",
            tags=["network", "sniffing", "analysis"]
        ),
        ToolDefinition(
            name="tcpdump_analysis",
            description="Advanced tcpdump analysis",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string", "default": "eth0"},
                    "expression": {"type": "string", "default": ""},
                    "count": {"type": "integer", "default": 100}
                },
                "required": ["interface"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="tcpdump -i {interface} -c {count} {expression}",
            tags=["network", "packet", "analysis"]
        ),
        ToolDefinition(
            name="wireshark_analysis",
            description="Wireshark packet analysis integration",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "capture_file": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "full"}
                },
                "required": ["capture_file"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="wireshark_operations",
            tags=["network", "packet", "analysis"]
        ),
        ToolDefinition(
            name="ngrep_capture",
            description="ngrep - Network grep for packet analysis",
            category=ToolCategory.NETWORK_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "pattern": {"type": "string"},
                    "interface": {"type": "string", "default": "eth0"}
                },
                "required": ["pattern"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="ngrep -d {interface} {pattern}",
            tags=["network", "grep", "packet"]
        )
    ]

    return tools
