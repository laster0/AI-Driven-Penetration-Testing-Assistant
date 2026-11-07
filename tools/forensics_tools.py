"""
Digital Forensics Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of digital forensics tool definitions"""
    tools = [
        ToolDefinition(
            name="autopsy_analysis",
            description="Autopsy - Digital forensics platform",
            category=ToolCategory.FORENSICS,
            input_schema={
                "type": "object",
                "properties": {
                    "evidence_file": {"type": "string"},
                    "case_name": {"type": "string", "default": "forensics_case"}
                },
                "required": ["evidence_file"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="autopsy_operations",
            tags=["forensics", "autopsy", "analysis"]
        ),
        ToolDefinition(
            name="volatility_analysis",
            description="Volatility - Memory forensics framework",
            category=ToolCategory.FORENSICS,
            input_schema={
                "type": "object",
                "properties": {
                    "memory_file": {"type": "string"},
                    "profile": {"type": "string", "default": ""},
                    "plugins": {"type": "string", "default": ""}
                },
                "required": ["memory_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="volatility -f {memory_file} --profile={profile} {plugins}",
            tags=["forensics", "memory", "analysis"]
        ),
        ToolDefinition(
            name="sleuthkit_analysis",
            description="Sleuth Kit - File system analysis",
            category=ToolCategory.FORENSICS,
            input_schema={
                "type": "object",
                "properties": {
                    "image_file": {"type": "string"},
                    "command": {"type": "string", "default": "fls"},
                    "inode": {"type": "string", "default": ""}
                },
                "required": ["image_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="fls -r {image_file} {inode}",
            tags=["forensics", "filesystem", "analysis"]
        ),
        ToolDefinition(
            name="binwalk_analysis",
            description="Binwalk - Firmware analysis tool",
            category=ToolCategory.FORENSICS,
            input_schema={
                "type": "object",
                "properties": {
                    "firmware_file": {"type": "string"},
                    "extract": {"type": "boolean", "default": False},
                    "signature_scan": {"type": "boolean", "default": True}
                },
                "required": ["firmware_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="binwalk {firmware_file} -e {extract} -M {signature_scan}",
            tags=["forensics", "firmware", "analysis"]
        ),
        ToolDefinition(
            name="bulk_extractor_scan",
            description="Bulk Extractor - Digital forensics feature extraction",
            category=ToolCategory.FORENSICS,
            input_schema={
                "type": "object",
                "properties": {
                    "image_file": {"type": "string"},
                    "output_dir": {"type": "string", "default": "/tmp/bulk_extractor_output"}
                },
                "required": ["image_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="bulk_extractor -o {output_dir} {image_file}",
            tags=["forensics", "feature_extraction", "analysis"]
        ),
        ToolDefinition(
            name="guymager_imaging",
            description="Guymager - Forensic disk imager",
            category=ToolCategory.FORENSICS,
            input_schema={
                "type": "object",
                "properties": {
                    "source_device": {"type": "string"},
                    "destination_file": {"type": "string"},
                    "format": {"type": "string", "default": "E01"}
                },
                "required": ["source_device", "destination_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="guymager --source {source_device} --dest {destination_file} --format {format}",
            requires_root=True,
            tags=["forensics", "imaging", "disk"]
        ),
        ToolDefinition(
            name="foremost_recovery",
            description="Foremost - File recovery tool",
            category=ToolCategory.FORENSICS,
            input_schema={
                "type": "object",
                "properties": {
                    "image_file": {"type": "string"},
                    "output_dir": {"type": "string", "default": "/tmp/foremost_output"},
                    "file_types": {"type": "string", "default": "all"}
                },
                "required": ["image_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="foremost -i {image_file} -o {output_dir} -t {file_types}",
            tags=["forensics", "recovery", "file"]
        ),
        ToolDefinition(
            name="scalpel_recovery",
            description="Scalpel - Fast file carver",
            category=ToolCategory.FORENSICS,
            input_schema={
                "type": "object",
                "properties": {
                    "image_file": {"type": "string"},
                    "output_dir": {"type": "string", "default": "/tmp/scalpel_output"},
                    "config_file": {"type": "string", "default": ""}
                },
                "required": ["image_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="scalpel -o {output_dir} -c {config_file} {image_file}",
            tags=["forensics", "recovery", "carving"]
        ),
        ToolDefinition(
            name="photo_rec_recovery",
            description="PhotoRec - File recovery tool",
            category=ToolCategory.FORENSICS,
            input_schema={
                "type": "object",
                "properties": {
                    "device": {"type": "string"},
                    "output_dir": {"type": "string", "default": "/tmp/photorec_output"},
                    "file_system": {"type": "string", "default": "other"}
                },
                "required": ["device"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="photorec /d {device} /cmd {output_dir} options {file_system}",
            tags=["forensics", "recovery", "file"]
        ),
        ToolDefinition(
            name="dd_rescue_imaging",
            description="ddrescue - Data recovery tool",
            category=ToolCategory.FORENSICS,
            input_schema={
                "type": "object",
                "properties": {
                    "source": {"type": "string"},
                    "destination": {"type": "string"},
                    "log_file": {"type": "string", "default": "/tmp/ddrescue.log"}
                },
                "required": ["source", "destination"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="ddrescue -f {source} {destination} {log_file}",
            requires_root=True,
            tags=["forensics", "recovery", "imaging"]
        )
    ]

    return tools
