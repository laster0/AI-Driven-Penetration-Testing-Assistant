"""
Reconnaissance Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of reconnaissance tool definitions"""
    tools = [
        ToolDefinition(
            name="recon_automation",
            description="Automated reconnaissance framework",
            category=ToolCategory.RECONNAISSANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "depth": {"type": "integer", "default": 3},
                    "techniques": {"type": "string", "default": "all"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="reconnaissance_automation",
            tags=["reconnaissance", "automation", "comprehensive"]
        ),
        ToolDefinition(
            name="recon_pipeline",
            description="Reconnaissance pipeline orchestrator",
            category=ToolCategory.RECONNAISSANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "stages": {"type": "string", "default": "dns,subdomain,port,tech"},
                    "parallel": {"type": "boolean", "default": True}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="recon_pipeline_orchestrator",
            tags=["reconnaissance", "pipeline", "orchestration"]
        ),
        ToolDefinition(
            name="aquatone_scan",
            description="Aquatone - Attack surface reconnaissance",
            category=ToolCategory.RECONNAISSANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "ports": {"type": "string", "default": "80,443,8080"},
                    "output_dir": {"type": "string", "default": "/tmp/aquatone"}
                },
                "required": ["domain"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="aquatone -d {domain} -p {ports} -o {output_dir}",
            tags=["reconnaissance", "attack_surface", "visual"]
        ),
        ToolDefinition(
            name="eyewitness_scan",
            description="EyeWitness - Web screenshot and header capture",
            category=ToolCategory.RECONNAISSANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "targets_file": {"type": "string"},
                    "timeout": {"type": "integer", "default": 7},
                    "user_agent": {"type": "string", "default": ""}
                },
                "required": ["targets_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="EyeWitness -f {targets_file} --timeout {timeout} --user-agent {user_agent}",
            tags=["reconnaissance", "screenshot", "web"]
        ),
        ToolDefinition(
            name="gobuster_web_scan",
            description="Enhanced web content discovery",
            category=ToolCategory.RECONNAISSANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "extensions": {"type": "string", "default": "php,html,js,asp,aspx"},
                    "threads": {"type": "integer", "default": 10}
                },
                "required": ["url"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="gobuster dir -u {url} -x {extensions} -t {threads}",
            tags=["reconnaissance", "web", "discovery"]
        ),
        ToolDefinition(
            name="wafw00f_detection",
            description="Web Application Firewall detection",
            category=ToolCategory.RECONNAISSANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "headers": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="wafw00f {target} {headers}",
            tags=["reconnaissance", "waf", "detection"]
        ),
        ToolDefinition(
            name="wpscan_recon",
            description="WordPress reconnaissance",
            category=ToolCategory.RECONNAISSANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "enumerate": {"type": "string", "default": "u,t,vp"}
                },
                "required": ["url"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="wpscan --url {url} --enumerate {enumerate}",
            tags=["reconnaissance", "wordpress", "cms"]
        ),
        ToolDefinition(
            name="joomscan_recon",
            description="Joomla reconnaissance",
            category=ToolCategory.RECONNAISSANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "check": {"type": "string", "default": "all"}
                },
                "required": ["url"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="joomscan -u {url} --check {check}",
            tags=["reconnaissance", "joomla", "cms"]
        ),
        ToolDefinition(
            name="droopescan_recon",
            description="Drupal reconnaissance",
            category=ToolCategory.RECONNAISSANCE,
            input_schema={
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "mode": {"type": "string", "default": "standard"}
                },
                "required": ["url"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="droopescan scan {url} --mode {mode}",
            tags=["reconnaissance", "drupal", "cms"]
       
        )
    ]

    return tools
