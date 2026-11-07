"""
Cloud Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of cloud security tool definitions"""
    tools = [
        ToolDefinition(
            name="prowler_scan",
            description="Prowler - AWS security assessment tool",
            category=ToolCategory.CLOUD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "provider": {"type": "string", "default": "aws"},
                    "profile": {"type": "string", "default": "default"},
                    "region": {"type": "string", "default": ""},
                    "checks": {"type": "string", "default": ""},
                    "output_dir": {"type": "string", "default": "/tmp/prowler_output"},
                    "output_format": {"type": "string", "default": "json"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="prowler {provider} --profile {profile} --region {region} --checks {checks} --output-dir {output_dir} --output-format {output_format}",
            tags=["cloud", "aws", "security"]
        ),
        ToolDefinition(
            name="scout_suite_assessment",
            description="Scout Suite - Multi-cloud security auditing",
            category=ToolCategory.CLOUD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "provider": {"type": "string", "default": "aws"},
                    "profile": {"type": "string", "default": "default"},
                    "report_dir": {"type": "string", "default": "/tmp/scout-suite"},
                    "services": {"type": "string", "default": ""}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="Scout2 {provider} --profile {profile} --report-dir {report_dir} --services {services}",
            tags=["cloud", "multi_cloud", "auditing"]
        ),
        ToolDefinition(
            name="cloudmapper_analysis",
            description="CloudMapper - AWS network visualization",
            category=ToolCategory.CLOUD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "action": {"type": "string", "default": "collect"},
                    "account": {"type": "string", "default": ""},
                    "config": {"type": "string", "default": "config.json"}
                },
                "required": ["action"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="cloudmapper.py {action} --account {account} --config {config}",
            tags=["cloud", "aws", "visualization"]
        ),
        ToolDefinition(
            name="pacu_exploitation",
            description="Pacu - AWS exploitation framework",
            category=ToolCategory.CLOUD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "session_name": {"type": "string", "default": "hexstrike_session"},
                    "modules": {"type": "string", "default": ""},
                    "regions": {"type": "string", "default": ""}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="pacu --session {session_name} --exec {modules} --regions {regions}",
            dangerous=True,
            tags=["cloud", "aws", "exploitation"]
        ),
        ToolDefinition(
            name="azscan_scan",
            description="AZScan - Azure security scanner",
            category=ToolCategory.CLOUD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "subscription_id": {"type": "string"},
                    "resource_group": {"type": "string", "default": ""}
                },
                "required": ["subscription_id"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="azscan --subscription {subscription_id} --resource-group {resource_group}",
            tags=["cloud", "azure", "scanner"]
        ),
        ToolDefinition(
            name="gcp_scanner",
            description="GCP Security Scanner",
            category=ToolCategory.CLOUD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "project_id": {"type": "string"},
                    "organization": {"type": "string", "default": ""}
                },
                "required": ["project_id"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="gcp_security_operations",
            tags=["cloud", "gcp", "scanner"]
        ),
        ToolDefinition(
            name="aws_config_scan",
            description="AWS Config security scanning",
            category=ToolCategory.CLOUD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "region": {"type": "string", "default": "us-east-1"},
                    "service": {"type": "string", "default": "all"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="aws_config_operations",
            tags=["cloud", "aws", "config"]
        ),
        ToolDefinition(
            name="azure_sentinel",
            description="Azure Sentinel security operations",
            category=ToolCategory.CLOUD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "workspace_id": {"type": "string"},
                    "query": {"type": "string", "default": ""}
                },
                "required": ["workspace_id"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="azure_sentinel_operations",
            tags=["cloud", "azure", "siem"]
        ),
        ToolDefinition(
            name="google_cloud_security",
            description="Google Cloud Security Command Center",
            category=ToolCategory.CLOUD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "project_id": {"type": "string"},
                    "organization": {"type": "string", "default": ""}
                },
                "required": ["project_id"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="gcp_security_operations",
            tags=["cloud", "gcp", "security"]
        ),
        ToolDefinition(
            name="cloudtrail_analysis",
            description="AWS CloudTrail log analysis",
            category=ToolCategory.CLOUD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "trail_name": {"type": "string"},
                    "time_range": {"type": "string", "default": "24h"}
                },
                "required": ["trail_name"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="cloudtrail_operations",
            tags=["cloud", "aws", "logging"]
        ),
        ToolDefinition(
            name="cloudwatch_logs",
            description="CloudWatch logs analysis",
            category=ToolCategory.CLOUD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "log_group": {"type": "string"},
                    "time_range": {"type": "string", "default": "1h"}
                },
                "required": ["log_group"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="cloudwatch_operations",
            tags=["cloud", "aws", "logging"]
        )
    ]

    return tools
