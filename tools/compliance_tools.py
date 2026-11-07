"""
Compliance Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of compliance tool definitions"""
    tools = [
        ToolDefinition(
            name="pci_dss_scan",
            description="PCI DSS compliance scanning",
            category=ToolCategory.COMPLIANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "scope": {"type": "string", "default": "full"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="pci_dss_operations",
            tags=["compliance", "pci_dss", "security"]
        ),
        ToolDefinition(
            name="hipaa_scan",
            description="HIPAA compliance scanning",
            category=ToolCategory.COMPLIANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "scope": {"type": "string", "default": "full"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="hipaa_operations",
            tags=["compliance", "hipaa", "healthcare"]
        ),
        ToolDefinition(
            name="gdpr_scan",
            description="GDPR compliance scanning",
            category=ToolCategory.COMPLIANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "data_scope": {"type": "string", "default": "personal_data"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="gdpr_operations",
            tags=["compliance", "gdpr", "privacy"]
        ),
        ToolDefinition(
            name="soc2_scan",
            description="SOC 2 compliance scanning",
            category=ToolCategory.COMPLIANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "trust_criteria": {"type": "string", "default": "all"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="soc2_operations",
            tags=["compliance", "soc2", "security"]
        ),
        ToolDefinition(
            name="iso27001_scan",
            description="ISO 27001 compliance scanning",
            category=ToolCategory.COMPLIANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "controls": {"type": "string", "default": "all"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="iso27001_operations",
            tags=["compliance", "iso27001", "security"]
        ),
        ToolDefinition(
            name="nist_scan",
            description="NIST compliance scanning",
            category=ToolCategory.COMPLIANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "framework": {"type": "string", "default": "800-53"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="nist_operations",
            tags=["compliance", "nist", "security"]
        ),
        ToolDefinition(
            name="cis_benchmark",
            description="CIS Benchmark scanning",
            category=ToolCategory.COMPLIANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "benchmark": {"type": "string", "default": "ubuntu_20.04"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="cis-benchmark -t {target} -b {benchmark}",
            tags=["compliance", "cis", "benchmark"]
        ),
        ToolDefinition(
            name="audit_report",
            description="Security audit report generation",
            category=ToolCategory.COMPLIANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "framework": {"type": "string", "default": "custom"},
                    "output_format": {"type": "string", "default": "pdf"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="audit_report_operations",
            tags=["compliance", "audit", "reporting"]
        ),
        ToolDefinition(
            name="policy_checker",
            description="Security policy compliance checker",
            category=ToolCategory.COMPLIANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "policy_file": {"type": "string"},
                    "target": {"type": "string"}
                },
                "required": ["policy_file", "target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="policy_checker_operations",
            tags=["compliance", "policy", "checking"]
        ),
        ToolDefinition(
            name="compliance_dashboard",
            description="Compliance dashboard generation",
            category=ToolCategory.COMPLIANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "frameworks": {"type": "string", "default": "all"},
                    "time_period": {"type": "string", "default": "monthly"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="compliance_dashboard_operations",
            tags=["compliance", "dashboard", "reporting"]
        )
    ]
    return tools
