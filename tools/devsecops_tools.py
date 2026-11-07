"""
DevSecOps Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of DevSecOps tool definitions"""
    tools = [
        ToolDefinition(
            name="sast_scan",
            description="Static Application Security Testing",
            category=ToolCategory.DEVSECOPS,
            input_schema={
                "type": "object",
                "properties": {
                    "project_path": {"type": "string"},
                    "language": {"type": "string", "default": "auto"},
                    "output_format": {"type": "string", "default": "json"}
                },
                "required": ["project_path"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="sast_operations",
            tags=["devsecops", "sast", "testing"]
        ),
        ToolDefinition(
            name="dast_scan",
            description="Dynamic Application Security Testing",
            category=ToolCategory.DEVSECOPS,
            input_schema={
                "type": "object",
                "properties": {
                    "target_url": {"type": "string"},
                    "scan_depth": {"type": "string", "default": "standard"}
                },
                "required": ["target_url"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="dast_operations",
            tags=["devsecops", "dast", "testing"]
        ),
        ToolDefinition(
            name="dependency_check",
            description="Dependency vulnerability scanning",
            category=ToolCategory.DEVSECOPS,
            input_schema={
                "type": "object",
                "properties": {
                    "project_path": {"type": "string"},
                    "package_manager": {"type": "string", "default": "auto"}
                },
                "required": ["project_path"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="dependency-check --scan {project_path}",
            tags=["devsecops", "dependencies", "scanning"]
        ),
        ToolDefinition(
            name="snyk_scan",
            description="Snyk vulnerability scanner",
            category=ToolCategory.DEVSECOPS,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "severity": {"type": "string", "default": "high"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="snyk test {target} --severity-threshold={severity}",
            tags=["devsecops", "snyk", "scanning"]
        ),
        ToolDefinition(
            name="sonarqube_scan",
            description="SonarQube code quality and security analysis",
            category=ToolCategory.DEVSECOPS,
            input_schema={
                "type": "object",
                "properties": {
                    "project_key": {"type": "string"},
                    "project_path": {"type": "string", "default": "."}
                },
                "required": ["project_key"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="sonar-scanner -Dsonar.projectKey={project_key} -Dsonar.sources={project_path}",
            tags=["devsecops", "sonarqube", "quality"]
        ),
        ToolDefinition(
            name="bandit_scan",
            description="Bandit - Python security linter",
            category=ToolCategory.DEVSECOPS,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "severity": {"type": "string", "default": "medium"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="bandit -r {target} -ll {severity}",
            tags=["devsecops", "python", "security"]
        ),
        ToolDefinition(
            name="eslint_security",
            description="ESLint with security plugins",
            category=ToolCategory.DEVSECOPS,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "config": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="eslint {target} -c {config}",
            tags=["devsecops", "javascript", "security"]
        ),
        ToolDefinition(
            name="brakeman_scan",
            description="Brakeman - Ruby on Rails security scanner",
            category=ToolCategory.DEVSECOPS,
            input_schema={
                "type": "object",
                "properties": {
                    "rails_app": {"type": "string"},
                    "output_format": {"type": "string", "default": "text"}
                },
                "required": ["rails_app"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="brakeman --output {output_format} --path {rails_app}",
            tags=["devsecops", "ruby", "rails"]
        ),
        ToolDefinition(
            name="checkmarx_scan",
            description="Checkmarx SAST integration",
            category=ToolCategory.DEVSECOPS,
            input_schema={
                "type": "object",
                "properties": {
                    "project_id": {"type": "string"},
                    "scan_type": {"type": "string", "default": "full"}
                },
                "required": ["project_id"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="checkmarx_operations",
            tags=["devsecops", "sast", "commercial"]
        ),
        ToolDefinition(
            name="veracode_scan",
            description="Veracode security scanning",
            category=ToolCategory.DEVSECOPS,
            input_schema={
                "type": "object",
                "properties": {
                    "application_id": {"type": "string"},
                    "scan_type": {"type": "string", "default": "static"}
                },
                "required": ["application_id"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="veracode_operations",
            tags=["devsecops", "scanning", "commercial"]
        )
    ]
    return tools
