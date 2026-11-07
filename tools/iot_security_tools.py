"""
IoT Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of IoT security tool definitions"""
    tools = [
        ToolDefinition(
            name="firmware_analysis",
            description="Firmware analysis toolkit",
            category=ToolCategory.IOT_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "firmware_file": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "full"}
                },
                "required": ["firmware_file"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="firmware_analysis_operations",
            tags=["iot", "firmware", "analysis"]
        ),
        ToolDefinition(
            name="iotseeker_scan",
            description="IoTSeeker - IoT device vulnerability scanner",
            category=ToolCategory.IOT_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "device_type": {"type": "string", "default": "auto"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="iotseeker -t {target} -d {device_type}",
            tags=["iot", "scanner", "device"]
        ),
        ToolDefinition(
            name="router_scan",
            description="Router security scanner",
            category=ToolCategory.IOT_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "scan_type": {"type": "string", "default": "comprehensive"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="router_security_operations",
            tags=["iot", "router", "network"]
        ),
        ToolDefinition(
            name="shodan_iot_search",
            description="Shodan IoT device search",
            category=ToolCategory.IOT_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "device_type": {"type": "string", "default": ""}
                },
                "required": ["query"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="shodan_iot_operations",
            tags=["iot", "shodan", "search"]
        ),
        ToolDefinition(
            name="mirai_scan",
            description="Mirai botnet detection and analysis",
            category=ToolCategory.IOT_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "detection"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="mirai_analysis_operations",
            tags=["iot", "botnet", "malware"]
        ),
        ToolDefinition(
            name="thingspeak_scan",
            description="ThingSpeak IoT platform security",
            category=ToolCategory.IOT_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "channel_id": {"type": "string"},
                    "api_key": {"type": "string", "default": ""}
                },
                "required": ["channel_id"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="thingspeak_operations",
            tags=["iot", "platform", "api"]
        ),
        ToolDefinition(
            name="mqtt_security",
            description="MQTT protocol security testing",
            category=ToolCategory.IOT_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "broker": {"type": "string"},
                    "port": {"type": "integer", "default": 1883},
                    "test_type": {"type": "string", "default": "full"}
                },
                "required": ["broker"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="mqtt_security_operations",
            tags=["iot", "mqtt", "protocol"]
        ),
        ToolDefinition(
            name="coap_security",
            description="CoAP protocol security testing",
            category=ToolCategory.IOT_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "test_type": {"type": "string", "default": "full"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="coap_security_operations",
            tags=["iot", "coap", "protocol"]
        ),
        ToolDefinition(
            name="zigbee_scan",
            description="Zigbee protocol security analysis",
            category=ToolCategory.IOT_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "channel": {"type": "integer", "default": 11},
                    "pan_id": {"type": "string", "default": ""}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="zigbee_operations",
            tags=["iot", "zigbee", "wireless"]
        ),
        ToolDefinition(
            name="ble_security",
            description="Bluetooth Low Energy security testing",
            category=ToolCategory.IOT_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "device_address": {"type": "string"},
                    "scan_type": {"type": "string", "default": "full"}
                },
                "required": ["device_address"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="ble_security_operations",
            tags=["iot", "bluetooth", "wireless"]
        )
    ]
    return tools
