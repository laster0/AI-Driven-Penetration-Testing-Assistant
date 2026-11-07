"""
Physical Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of physical security tool definitions"""
    tools = [
        ToolDefinition(
            name="rfid_analysis",
            description="RFID card analysis and cloning",
            category=ToolCategory.PHYSICAL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "device": {"type": "string", "default": "proxmark3"},
                    "operation": {"type": "string", "default": "read"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="proxmark3 {operation}",
            dangerous=True,
            tags=["physical", "rfid", "access"]
        ),
        ToolDefinition(
            name="lockpicking_sim",
            description="Lock picking simulation and analysis",
            category=ToolCategory.PHYSICAL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "lock_type": {"type": "string", "default": "pin_tumbler"},
                    "analysis": {"type": "boolean", "default": True}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="lockpicking_operations",
            tags=["physical", "lock", "security"]
        ),
        ToolDefinition(
            name="badge_analysis",
            description="Access badge analysis",
            category=ToolCategory.PHYSICAL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "badge_image": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "full"}
                },
                "required": ["badge_image"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="badge_analysis_operations",
            tags=["physical", "badge", "access"]
        ),
        ToolDefinition(
            name="cctv_analysis",
            description="CCTV system security analysis",
            category=ToolCategory.PHYSICAL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "configuration"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="cctv_operations",
            tags=["physical", "cctv", "surveillance"]
        ),
        ToolDefinition(
            name="key_cutter_analysis",
            description="Key duplication analysis",
            category=ToolCategory.PHYSICAL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "key_image": {"type": "string"},
                    "key_type": {"type": "string", "default": "standard"}
                },
                "required": ["key_image"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="key_cutter_operations",
            dangerous=True,
            tags=["physical", "key", "access"]
        ),
        ToolDefinition(
            name="door_access_scan",
            description="Door access control system analysis",
            category=ToolCategory.PHYSICAL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "protocol": {"type": "string", "default": "wiegand"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="door_access_operations",
            tags=["physical", "access", "control"]
        ),
        ToolDefinition(
            name="vehicle_security",
            description="Vehicle security system analysis",
            category=ToolCategory.PHYSICAL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "vehicle_type": {"type": "string", "default": "car"},
                    "security_system": {"type": "string", "default": "immobilizer"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="vehicle_security_operations",
            tags=["physical", "vehicle", "security"]
        ),
        ToolDefinition(
            name="biometric_analysis",
            description="Biometric system security analysis",
            category=ToolCategory.PHYSICAL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "biometric_type": {"type": "string", "default": "fingerprint"},
                    "analysis_depth": {"type": "string", "default": "full"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="biometric_operations",
            tags=["physical", "biometric", "security"]
        ),
        ToolDefinition(
            name="physical_inventory",
            description="Physical security inventory",
            category=ToolCategory.PHYSICAL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "location": {"type": "string"},
                    "inventory_type": {"type": "string", "default": "all"}
                },
                "required": ["location"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="physical_inventory_operations",
            tags=["physical", "inventory", "security"]
        ),
        ToolDefinition(
            name="perimeter_scan",
            description="Physical perimeter security analysis",
            category=ToolCategory.PHYSICAL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "location": {"type": "string"},
                    "scan_type": {"type": "string", "default": "full"}
                },
                "required": ["location"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="perimeter_operations",
            tags=["physical", "perimeter", "security"]
        )
    ]
    return tools
