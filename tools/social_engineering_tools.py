"""
Social Engineering Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of social engineering tool definitions"""
    tools = [
        ToolDefinition(
            name="setoolkit",
            description="Social-Engineer Toolkit",
            category=ToolCategory.SOCIAL_ENGINEERING,
            input_schema={
                "type": "object",
                "properties": {
                    "attack_type": {"type": "string", "default": " phishing"},
                    "target": {"type": "string", "default": ""}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="setoolkit {attack_type}",
            dangerous=True,
            tags=["social_engineering", "phishing", "toolkit"]
        ),
        ToolDefinition(
            name="phishing_generator",
            description="Phishing page generator",
            category=ToolCategory.SOCIAL_ENGINEERING,
            input_schema={
                "type": "object",
                "properties": {
                    "target_site": {"type": "string"},
                    "template": {"type": "string", "default": "default"}
                },
                "required": ["target_site"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="phishing_generator_operations",
            dangerous=True,
            tags=["social_engineering", "phishing", "generator"]
        ),
        ToolDefinition(
            name="email_spoofing",
            description="Email spoofing testing",
            category=ToolCategory.SOCIAL_ENGINEERING,
            input_schema={
                "type": "object",
                "properties": {
                    "target_email": {"type": "string"},
                    "from_address": {"type": "string", "default": ""},
                    "template": {"type": "string", "default": ""}
                },
                "required": ["target_email"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="email_spoofing_operations",
            dangerous=True,
            tags=["social_engineering", "email", "spoofing"]
        ),
        ToolDefinition(
            name="template_injection",
            description="Template injection attacks",
            category=ToolCategory.SOCIAL_ENGINEERING,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "template_engine": {"type": "string", "default": "jinja2"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="template_injection_operations",
            dangerous=True,
            tags=["social_engineering", "template", "injection"]
        ),
        ToolDefinition(
            name="osint_profiles",
            description="OSINT profile gathering",
            category=ToolCategory.SOCIAL_ENGINEERING,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "sources": {"type": "string", "default": "all"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="osint_profile_operations",
            tags=["social_engineering", "osint", "profiling"]
        ),
        ToolDefinition(
            name="deep_search",
            description="Deep web search operations",
            category=ToolCategory.SOCIAL_ENGINEERING,
            input_schema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "search_engines": {"type": "string", "default": "all"}
                },
                "required": ["query"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="deep_search_operations",
            tags=["social_engineering", "search", "deep_web"]
        ),
        ToolDefinition(
            name="metadata_analysis",
            description="Metadata extraction and analysis",
            category=ToolCategory.SOCIAL_ENGINEERING,
            input_schema={
                "type": "object",
                "properties": {
                    "file": {"type": "string"},
                    "extraction_depth": {"type": "string", "default": "full"}
                },
                "required": ["file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="exiftool {file}",
            tags=["social_engineering", "metadata", "extraction"]
        ),
        ToolDefinition(
            name="social_media_scan",
            description="Social media profile analysis",
            category=ToolCategory.SOCIAL_ENGINEERING,
            input_schema={
                "type": "object",
                "properties": {
                    "username": {"type": "string"},
                    "platforms": {"type": "string", "default": "all"}
                },
                "required": ["username"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="social_media_operations",
            tags=["social_engineering", "social_media", "profiling"]
        ),
        ToolDefinition(
            name="phone_spoofing",
            description="Phone number spoofing testing",
            category=ToolCategory.SOCIAL_ENGINEERING,
            input_schema={
                "type": "object",
                "properties": {
                    "target_number": {"type": "string"},
                    "spoofed_number": {"type": "string", "default": ""}
                },
                "required": ["target_number"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="phone_spoofing_operations",
            dangerous=True,
            tags=["social_engineering", "phone", "spoofing"]
        ),
        ToolDefinition(
            name="voice_phishing",
            description="Voice phishing simulation",
            category=ToolCategory.SOCIAL_ENGINEERING,
            input_schema={
                "type": "object",
                "properties": {
                    "target_number": {"type": "string"},
                    "script": {"type": "string", "default": ""}
                },
                "required": ["target_number"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="voice_phishing_operations",
            dangerous=True,
            tags=["social_engineering", "voice", "phishing"]
        )
    ]
    return tools
