"""
File System Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of file system security tool definitions"""
    tools = [
        ToolDefinition(
            name="file_permissions",
            description="File permissions analysis",
            category=ToolCategory.FILE_SYSTEM_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "recursive": {"type": "boolean", "default": True}
                },
                "required": ["path"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="ls -la {path}",
            tags=["filesystem", "permissions", "linux"]
        ),
        ToolDefinition(
            name="hidden_files",
            description="Hidden files detection",
            category=ToolCategory.FILE_SYSTEM_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "path": {"type": "string", "default": "/"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="find {path} -name '.*'",
            tags=["filesystem", "hidden", "detection"]
        ),
        ToolDefinition(
            name="suid_files",
            description="SUID/SGID files analysis",
            category=ToolCategory.FILE_SYSTEM_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "path": {"type": "string", "default": "/"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="find {path} -perm -4000 -o -perm -2000",
            tags=["filesystem", "suid", "privilege_escalation"]
        ),
        ToolDefinition(
            name="world_writable",
            description="World-writable files detection",
            category=ToolCategory.FILE_SYSTEM_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "path": {"type": "string", "default": "/"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="find {path} -perm -0002",
            tags=["filesystem", "permissions", "security"]
        ),
        ToolDefinition(
            name="file_integrity",
            description="File integrity monitoring",
            category=ToolCategory.FILE_SYSTEM_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "baseline": {"type": "string", "default": ""}
                },
                "required": ["path"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="file_integrity_operations",
            tags=["filesystem", "integrity", "monitoring"]
        ),
        ToolDefinition(
            name="steganography_scan",
            description="Steganography detection",
            category=ToolCategory.FILE_SYSTEM_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "file": {"type": "string"},
                    "technique": {"type": "string", "default": "all"}
                },
                "required": ["file"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="steganography_operations",
            tags=["filesystem", "steganography", "hidden"]
        ),
        ToolDefinition(
            name="disk_analysis",
            description="Disk analysis and forensics",
            category=ToolCategory.FILE_SYSTEM_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "device": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "full"}
                },
                "required": ["device"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="disk_analysis -d {device} -t {analysis_type}",
            tags=["filesystem", "disk", "forensics"]
        ),
        ToolDefinition(
            name="log_analysis",
            description="Log file analysis",
            category=ToolCategory.FILE_SYSTEM_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "log_file": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "security"}
                },
                "required": ["log_file"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="log_analysis_operations",
            tags=["filesystem", "logs", "analysis"]
        ),
        ToolDefinition(
            name="temp_files",
            description="Temporary files analysis",
            category=ToolCategory.FILE_SYSTEM_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "path": {"type": "string", "default": "/tmp"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="ls -la {path}",
            tags=["filesystem", "temp", "analysis"]
        ),
        ToolDefinition(
            name="backup_analysis",
            description="Backup file analysis",
            category=ToolCategory.FILE_SYSTEM_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "backup_path": {"type": "string"},
                    "backup_type": {"type": "string", "default": "auto"}
                },
                "required": ["backup_path"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="backup_analysis_operations",
            tags=["filesystem", "backup", "recovery"]
        )
    ]
    return tools
