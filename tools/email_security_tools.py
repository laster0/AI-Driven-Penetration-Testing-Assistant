"""
Email Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of email security tool definitions"""
    tools = [
        ToolDefinition(
            name="email_header_analysis",
            description="Email header analysis",
            category=ToolCategory.EMAIL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "email_file": {"type": "string"},
                    "analysis_depth": {"type": "string", "default": "full"}
                },
                "required": ["email_file"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="email_header_operations",
            tags=["email", "headers", "analysis"]
        ),
        ToolDefinition(
            name="phishing_detection",
            description="Phishing email detection",
            category=ToolCategory.EMAIL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "email_content": {"type": "string"},
                    "model": {"type": "string", "default": "advanced"}
                },
                "required": ["email_content"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="phishing_detection_operations",
            tags=["email", "phishing", "detection"]
        ),
        ToolDefinition(
            name="spam_analysis",
            description="Spam analysis and scoring",
            category=ToolCategory.EMAIL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "email_content": {"type": "string"},
                    "spam_filter": {"type": "string", "default": "bayesian"}
                },
                "required": ["email_content"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="spam_analysis_operations",
            tags=["email", "spam", "analysis"]
        ),
        ToolDefinition(
            name="malware_attachment",
            description="Email attachment malware analysis",
            category=ToolCategory.EMAIL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "attachment_file": {"type": "string"},
                    "scan_engines": {"type": "string", "default": "all"}
                },
                "required": ["attachment_file"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="attachment_analysis_operations",
            tags=["email", "malware", "attachment"]
        ),
        ToolDefinition(
            name="email_tracking",
            description="Email tracking pixel analysis",
            category=ToolCategory.EMAIL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "email_content": {"type": "string"},
                    "tracking_type": {"type": "string", "default": "all"}
                },
                "required": ["email_content"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="email_tracking_operations",
            tags=["email", "tracking", "privacy"]
        ),
        ToolDefinition(
            name="dkim_analysis",
            description="DKIM signature analysis",
            category=ToolCategory.EMAIL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "email_file": {"type": "string"},
                    "verification": {"type": "boolean", "default": True}
                },
                "required": ["email_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="dkimverify {email_file}",
            tags=["email", "dkim", "authentication"]
        ),
        ToolDefinition(
            name="spf_analysis",
            description="SPF record analysis",
            category=ToolCategory.EMAIL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="dig txt {domain} +short",
            tags=["email", "spf", "authentication"]
        ),
        ToolDefinition(
            name="dmarc_analysis",
            description="DMARC policy analysis",
            category=ToolCategory.EMAIL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="dig txt _dmarc.{domain} +short",
            tags=["email", "dmarc", "authentication"]
        ),
        ToolDefinition(
            name="email_enumeration",
            description="Email address enumeration",
            category=ToolCategory.EMAIL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "method": {"type": "string", "default": "smtp"}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="email_enumeration_operations",
            tags=["email", "enumeration", "reconnaissance"]
        ),
        ToolDefinition(
            name="email_security_audit",
            description="Comprehensive email security audit",
            category=ToolCategory.EMAIL_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "audit_depth": {"type": "string", "default": "full"}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="email_security_audit_operations",
            tags=["email", "audit", "comprehensive"]
        )
    ]
    return tools
