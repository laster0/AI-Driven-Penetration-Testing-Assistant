"""
Container Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of container security tool definitions"""
    tools = [
        ToolDefinition(
            name="trivy_scan",
            description="Trivy - Container and filesystem vulnerability scanner",
            category=ToolCategory.CONTAINER_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "scan_type": {"type": "string", "default": "image"},
                    "target": {"type": "string", "default": ""},
                    "output_format": {"type": "string", "default": "json"},
                    "severity": {"type": "string", "default": ""},
                    "output_file": {"type": "string", "default": ""}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="trivy {scan_type} {target} --format {output_format} --severity {severity} --output {output_file}",
            tags=["container", "vulnerability", "scanner"]
        ),
        ToolDefinition(
            name="clair_scan",
            description="Clair - Container static analysis",
            category=ToolCategory.CONTAINER_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "image": {"type": "string"},
                    "config": {"type": "string", "default": "/etc/clair/config.yaml"}
                },
                "required": ["image"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="clairctl analyze --config {config} {image}",
            tags=["container", "static_analysis", "vulnerability"]
        ),
        ToolDefinition(
            name="docker_bench_security",
            description="Docker Bench for Security",
            category=ToolCategory.CONTAINER_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "checks": {"type": "string", "default": ""},
                    "exclude": {"type": "string", "default": ""},
                    "output_file": {"type": "string", "default": "/tmp/docker-bench-results.json"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="docker-bench-security.sh -check {checks} -exclude {exclude} -output-file {output_file}",
            tags=["container", "docker", "benchmark"]
        ),
        ToolDefinition(
            name="kube_hunter_scan",
            description="kube-hunter - Kubernetes penetration testing",
            category=ToolCategory.CONTAINER_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string", "default": ""},
                    "remote": {"type": "string", "default": ""},
                    "active": {"type": "boolean", "default": False},
                    "report": {"type": "string", "default": "json"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="kube-hunter --target {target} --remote {remote} --active {active} --report {report}",
            dangerous=True,
            tags=["container", "kubernetes", "pentesting"]
        ),
        ToolDefinition(
            name="kube_bench_scan",
            description="kube-bench - CIS Kubernetes benchmark",
            category=ToolCategory.CONTAINER_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "targets": {"type": "string", "default": ""},
                    "version": {"type": "string", "default": ""},
                    "output_format": {"type": "string", "default": "json"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="kube-bench --targets {targets} --version {version} --output-format {output_format}",
            tags=["container", "kubernetes", "cis"]
        ),
        ToolDefinition(
            name="anchore_scan",
            description="Anchore - Container analysis and policy evaluation",
            category=ToolCategory.CONTAINER_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "image": {"type": "string"},
                    "policy": {"type": "string", "default": ""}
                },
                "required": ["image"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="anchore-cli image analyze {image} --policy {policy}",
            tags=["container", "analysis", "policy"]
        )
    ]

    return tools
