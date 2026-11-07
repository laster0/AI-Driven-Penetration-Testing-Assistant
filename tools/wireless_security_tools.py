"""
Wireless Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of wireless security tool definitions"""
    tools = [
        ToolDefinition(
            name="aircrack_suite",
            description="Aircrack-ng wireless security suite",
            category=ToolCategory.WIRELESS_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string"},
                    "operation": {"type": "string", "default": "scan"},
                    "target_bssid": {"type": "string", "default": ""}
                },
                "required": ["interface"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="airmon-ng start {interface}",
            requires_root=True,
            tags=["wireless", "wifi", "cracking"]
        ),
        ToolDefinition(
            name="wifite_scan",
            description="Wifite - Automated wireless attack tool",
            category=ToolCategory.WIRELESS_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string"},
                    "attack_type": {"type": "string", "default": "all"},
                    "crack": {"type": "boolean", "default": False}
                },
                "required": ["interface"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="wifite -i {interface} -{attack_type} --crack {crack}",
            dangerous=True,
            requires_root=True,
            tags=["wireless", "wifi", "automated"]
        ),
        ToolDefinition(
            name="reaver_scan",
            description="Reaver - WiFi Protected Setup attack tool",
            category=ToolCategory.WIRELESS_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string"},
                    "bssid": {"type": "string", "default": ""},
                    "channel": {"type": "integer", "default": 0}
                },
                "required": ["interface"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="reaver -i {interface} -b {bssid} -c {channel}",
            dangerous=True,
            requires_root=True,
            tags=["wireless", "wps", "attack"]
        ),
        ToolDefinition(
            name="kismet_scan",
            description="Kismet - Wireless network detector",
            category=ToolCategory.WIRELESS_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string"},
                    "output_file": {"type": "string", "default": "/tmp/kismet.netxml"}
                },
                "required": ["interface"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="kismet -c {interface} -o {output_file}",
            requires_root=True,
            tags=["wireless", "wifi", "detection"]
        ),
        ToolDefinition(
            name="wifiphisher_scan",
            description="Wifiphisher - Automated phishing attacks",
            category=ToolCategory.WIRELESS_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string"},
                    "attack_mode": {"type": "string", "default": "evil_twin"}
                },
                "required": ["interface"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="wifiphisher -i {interface} -e {attack_mode}",
            dangerous=True,
            requires_root=True,
            tags=["wireless", "phishing", "evil_twin"]
        ),
        ToolDefinition(
            name="fluxion_scan",
            description="Fluxion - Social engineering tool for WiFi",
            category=ToolCategory.WIRELESS_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string"},
                    "attack_type": {"type": "string", "default": "fish"}
                },
                "required": ["interface"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="fluxion -i {interface} -t {attack_type}",
            dangerous=True,
            requires_root=True,
            tags=["wireless", "phishing", "social_engineering"]
        ),
        ToolDefinition(
            name="bluetooth_scan",
            description="Bluetooth device scanning and analysis",
            category=ToolCategory.WIRELESS_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "interface": {"type": "string", "default": "hci0"},
                    "scan_type": {"type": "string", "default": "inquiry"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="hcitool -i {interface} {scan_type}",
            tags=["wireless", "bluetooth", "scan"]
        ),
        ToolDefinition(
            name="blue_hack_scan",
            description="Blue-hack - Bluetooth penetration testing",
            category=ToolCategory.WIRELESS_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target_address": {"type": "string"},
                    "attack_type": {"type": "string", "default": "info"}
                },
                "required": ["target_address"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="blue-hack -b {target_address} -t {attack_type}",
            dangerous=True,
            tags=["wireless", "bluetooth", "pentesting"]
        ),
        ToolDefinition(
            name="gnuradio_analysis",
            description="GNU Radio - Software defined radio",
            category=ToolCategory.WIRELESS_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "frequency": {"type": "string", "default": "915M"},
                    "analysis_type": {"type": "string", "default": "spectrum"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="gnuradio_operations",
            tags=["wireless", "sdr", "radio"]
        ),
        ToolDefinition(
            name="hackrf_scan",
            description="HackRF SDR operations",
            category=ToolCategory.WIRELESS_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "frequency": {"type": "string", "default": "915M"},
                    "operation": {"type": "string", "default": "receive"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="hackrf_transfer -f {frequency} -r /tmp/sdr_data.bin",
            tags=["wireless", "sdr", "hackrf"]
        )
    ]
    return tools
