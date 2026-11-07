"""
Web Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of web security tool definitions"""
    tools = [
        ToolDefinition(
            name="nuclei_scan",
            description="Nuclei - Fast and customizable vulnerability scanner",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "severity": {"type": "string", "default": ""},
                    "tags": {"type": "string", "default": ""},
                    "template": {"type": "string", "default": ""},
                    "additional_args": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="nuclei -u {target} -duc -severity {severity} -tags {tags} -t {template} {additional_args}",
            timeout=120,
            tags=["web", "vulnerability", "scanner"]
        ),
        ToolDefinition(
            name="burp_suite_scan",
            description="Burp Suite integration for web security scanning",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "scan_type": {"type": "string", "default": "crawl"},
                    "scope": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="burp_suite_integration",
            tags=["web", "scanner", "burp"]
        ),
        ToolDefinition(
            name="zap_scan",
            description="OWASP ZAP comprehensive web application scanner",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "scan_type": {"type": "string", "default": "spider"},
                    "mode": {"type": "string", "default": "attack"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="zap_operations",
            tags=["web", "scanner", "owasp"]
        ),
        ToolDefinition(
            name="sqlmap_scan",
            description="SQLMap - Automatic SQL injection tool",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "level": {"type": "integer", "default": 1},
                    "risk": {"type": "integer", "default": 1},
                    "technique": {"type": "string", "default": ""},
                    "dbms": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="sqlmap -u {target} --level={level} --risk={risk} --technique={technique} --dbms={dbms}",
            dangerous=True,
            tags=["web", "sql_injection", "database"]
        ),
        ToolDefinition(
            name="xsser_scan",
            description="XSSer - Cross-site scripting framework",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "mode": {"type": "string", "default": "url"},
                    "payloads": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="xsser -u {target} --mode={mode} --payloads={payloads}",
            tags=["web", "xss", "injection"]
        ),
        ToolDefinition(
            name="nikto_scan",
            description="Nikto - Web server scanner",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "ports": {"type": "string", "default": "80"},
                    "tuning": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="nikto -h {target} -p {ports} -Tuning {tuning}",
            timeout=120,
            tags=["web", "scanner", "server"]
        ),
        ToolDefinition(
            name="gobuster_scan",
            description="Gobuster - Directory/file, DNS and vhost busting tool",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "mode": {"type": "string", "default": "dir"},
                    "wordlist": {"type": "string", "default": "/usr/share/wordlists/dirb/common.txt"},
                    "additional_args": {"type": "string", "default": ""}
                },
                "required": ["url"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="gobuster {mode} -u {url} -w {wordlist} {additional_args}",
            tags=["web", "directory", "enumeration"]
        ),
        ToolDefinition(
            name="dirb_scan",
            description="DIRB - Web content scanner",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "wordlist": {"type": "string", "default": "/usr/share/wordlists/dirb/common.txt"},
                    "extensions": {"type": "string", "default": "php,html,htm"}
                },
                "required": ["url"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="dirb {url} {wordlist} -X {extensions}",
            tags=["web", "directory", "scanner"]
        ),
        ToolDefinition(
            name="ffuf_scan",
            description="FFUF - Fast web fuzzer for web application security",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "wordlist": {"type": "string", "default": "/usr/share/wordlists/seclists/Discovery/Web-Content/common.txt"},
                    "method": {"type": "string", "default": "FUZZ"},
                    "data": {"type": "string", "default": ""}
                },
                "required": ["url"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="ffuf -u {url} -w {wordlist} -X {method} -d {data}",
            tags=["web", "fuzzing", "discovery"]
        ),
        ToolDefinition(
            name="wfuzz_scan",
            description="WFuzz - Web application fuzzer",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "payloads": {"type": "string", "default": ""},
                    "post_data": {"type": "string", "default": ""}
                },
                "required": ["url"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="wfuzz -z {payloads} {url} -d {post_data}",
            tags=["web", "fuzzing", "brute_force"]
        ),
        ToolDefinition(
            name="wpscan_scan",
            description="WPScan - WordPress security scanner",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "enumerate": {"type": "string", "default": "u"},
                    "plugins": {"type": "boolean", "default": True}
                },
                "required": ["url"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="wpscan --url {url} --enumerate {enumerate} --plugins-detection {plugins}",
            tags=["web", "wordpress", "cms"]
        ),
        ToolDefinition(
            name="joomscan_scan",
            description="JoomScan - Joomla vulnerability scanner",
            category=ToolCategory.WEB_SECURITY,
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
            tags=["web", "joomla", "cms"]
        ),
        ToolDefinition(
            name="droopescan_scan",
            description="Droopescan - Drupal vulnerability scanner",
            category=ToolCategory.WEB_SECURITY,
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
            tags=["web", "drupal", "cms"]
        ),
        ToolDefinition(
            name="whatweb_scan",
            description="WhatWeb - Next generation web scanner",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "aggression": {"type": "integer", "default": 1},
                    "log_level": {"type": "string", "default": "verbose"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="whatweb -a {aggression} -v {target}",
            tags=["web", "fingerprinting", "reconnaissance"]
        ),
        ToolDefinition(
            name="wafw00f_scan",
            description="WAFW00F - Web Application Firewall fingerprinting tool",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "extra_headers": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="wafw00f {target} {extra_headers}",
            tags=["web", "waf", "fingerprinting"]
        ),
        ToolDefinition(
            name="wpscan_custom_scan",
            description="Custom WordPress security scanning",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "custom_scan": {"type": "string", "default": ""}
                },
                "required": ["url"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="wordpress_security_scan",
            tags=["web", "wordpress", "custom"]
        ),
        ToolDefinition(
            name="burp_repeater",
            description="Burp Suite Repeater functionality",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "request": {"type": "string"},
                    "target": {"type": "string", "default": ""}
                },
                "required": ["request"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="burp_repeater_operations",
            tags=["web", "burp", "repeater"]
        ),
        ToolDefinition(
            name="burp_intruder",
            description="Burp Suite Intruder functionality",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "attack_type": {"type": "string", "default": "sniper"},
                    "payloads": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="burp_intruder_operations",
            tags=["web", "burp", "intruder"]
        ),
        ToolDefinition(
            name="burp_decoder",
            description="Burp Suite Decoder functionality",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "input_data": {"type": "string"},
                    "decode_type": {"type": "string", "default": "auto"}
                },
                "required": ["input_data"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="burp_decoder_operations",
            tags=["web", "burp", "decoder"]
        ),
        ToolDefinition(
            name="arachni_scan",
            description="Arachni web application scanner",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "scan_type": {"type": "string", "default": "full"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="arachni {target} --scan-type {scan_type}",
            tags=["web", "scanner", "arachni"]
        ),
        ToolDefinition(
            name="skipfish_scan",
            description="Skipfish web application scanner",
            category=ToolCategory.WEB_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "output_dir": {"type": "string", "default": "/tmp/skipfish"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="skipfish -o {output_dir} {target}",
            tags=["web", "scanner", "google"]
        )
    ]

    return tools
