"""
Mobile Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of mobile security tool definitions"""
    tools = [
        ToolDefinition(
            name="mobSF_analysis",
            description="Mobile Security Framework - Mobile app security analysis",
            category=ToolCategory.MOBILE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "apk_file": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "static,dynamic"}
                },
                "required": ["apk_file"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="mobsf_operations",
            tags=["mobile", "android", "static_analysis"]
        ),
        ToolDefinition(
            name="drozer_scan",
            description="Drozer - Android security assessment framework",
            category=ToolCategory.MOBILE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "package": {"type": "string"},
                    "exploit": {"type": "string", "default": ""}
                },
                "required": ["package"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="drozer console connect --server {package} {exploit}",
            tags=["mobile", "android", "framework"]
        ),
        ToolDefinition(
            name="frida_analysis",
            description="Frida - Dynamic instrumentation toolkit",
            category=ToolCategory.MOBILE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "script": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="frida -U {target} -l {script}",
            tags=["mobile", "dynamic_analysis", "instrumentation"]
        ),
        ToolDefinition(
            name="objection_analysis",
            description="Objection - Runtime mobile exploration",
            category=ToolCategory.MOBILE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "command": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="objection -g {target} explore {command}",
            tags=["mobile", "runtime", "exploration"]
        ),
        ToolDefinition(
            name="apkinjector_scan",
            description="APKinjector - APK injection and analysis",
            category=ToolCategory.MOBILE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "apk_file": {"type": "string"},
                    "payload": {"type": "string", "default": ""}
                },
                "required": ["apk_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="apkinjector -i {apk_file} -p {payload}",
            dangerous=True,
            tags=["mobile", "android", "injection"]
        ),
        ToolDefinition(
            name="ios_analyzer",
            description="iOS application security analyzer",
            category=ToolCategory.MOBILE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "ipa_file": {"type": "string"},
                    "analysis_depth": {"type": "string", "default": "deep"}
                },
                "required": ["ipa_file"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="ios_security_analysis",
            tags=["mobile", "ios", "analysis"]
        ),
        ToolDefinition(
            name="adb_commands",
            description="ADB command execution for mobile security",
            category=ToolCategory.MOBILE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "device_id": {"type": "string", "default": ""},
                    "command": {"type": "string", "default": "shell pm list packages"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="adb -s {device_id} {command}",
            tags=["mobile", "android", "adb"]
        ),
        ToolDefinition(
            name="androwarn_scan",
            description="AndroWARN - Android malware analysis",
            category=ToolCategory.MOBILE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "apk_file": {"type": "string"},
                    "analysis_mode": {"type": "string", "default": "full"}
                },
                "required": ["apk_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="androwarn -i {apk_file} -m {analysis_mode}",
            tags=["mobile", "android", "malware"]
        ),
        ToolDefinition(
            name="marathon_scan",
            description="Marathon - Framework for analyzing Android applications",
            category=ToolCategory.MOBILE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "apk_file": {"type": "string"},
                    "permissions": {"type": "boolean", "default": True}
                },
                "required": ["apk_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="marathon -a {apk_file} -p {permissions}",
            tags=["mobile", "android", "analysis"]
        ),
        ToolDefinition(
            name="flowdroid_scan",
            description="FlowDroid - Static taint analysis for Android",
            category=ToolCategory.MOBILE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "apk_file": {"type": "string"},
                    "sources_sinks": {"type": "string", "default": ""}
                },
                "required": ["apk_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="flowdroid -i {apk_file} -s {sources_sinks}",
            tags=["mobile", "android", "taint_analysis"]
        )
    ]
    return tools
