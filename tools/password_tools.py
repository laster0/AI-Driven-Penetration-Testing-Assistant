"""
Password Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of password security tool definitions"""
    tools = [
        ToolDefinition(
            name="john_hash_crack",
            description="John the Ripper - Password cracker",
            category=ToolCategory.PASSWORD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "hash_file": {"type": "string"},
                    "wordlist": {"type": "string", "default": "/usr/share/wordlists/rockyou.txt"},
                    "format": {"type": "string", "default": "auto"},
                    "rules": {"type": "boolean", "default": False}
                },
                "required": ["hash_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="john --wordlist={wordlist} --format={format} --rules={rules} {hash_file}",
            dangerous=True,
            tags=["password", "cracking", "brute_force"]
        ),
        ToolDefinition(
            name="hashcat_crack",
            description="Hashcat - Advanced password recovery",
            category=ToolCategory.PASSWORD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "hash_file": {"type": "string"},
                    "hash_type": {"type": "string", "default": "0"},
                    "wordlist": {"type": "string", "default": ""},
                    "attack_mode": {"type": "string", "default": "0"}
                },
                "required": ["hash_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="hashcat -m {hash_type} -a {attack_mode} {wordlist} {hash_file}",
            dangerous=True,
            tags=["password", "cracking", "gpu"]
        ),
        ToolDefinition(
            name="hydra_attack",
            description="Hydra - Parallel login cracker",
            category=ToolCategory.PASSWORD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "service": {"type": "string", "default": "ssh"},
                    "username": {"type": "string", "default": ""},
                    "wordlist": {"type": "string", "default": ""},
                    "port": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="hydra -l {username} -P {wordlist} -s {port} {target} {service}",
            dangerous=True,
            tags=["password", "brute_force", "login"]
        ),
        ToolDefinition(
            name="medusa_attack",
            description="Medusa - Parallel, modular login brute-forcer",
            category=ToolCategory.PASSWORD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "module": {"type": "string", "default": "ssh"},
                    "username": {"type": "string", "default": ""},
                    "password": {"type": "string", "default": ""},
                    "port": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="medusa -h {target} -M {module} -u {username} -P {password} -n {port}",
            dangerous=True,
            tags=["password", "brute_force", "parallel"]
        ),
        ToolDefinition(
            name="crunch_wordlist",
            description="Crunch - Wordlist generator",
            category=ToolCategory.PASSWORD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "min_len": {"type": "integer", "default": 8},
                    "max_len": {"type": "integer", "default": 10},
                    "charset": {"type": "string", "default": "abcdefghijklmnopqrstuvwxyz"},
                    "output_file": {"type": "string", "default": "/tmp/crunch.txt"}
                },
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="crunch {min_len} {max_len} {charset} -o {output_file}",
            tags=["password", "wordlist", "generator"]
        ),
        ToolDefinition(
            name="cewl_wordlist",
            description="CeWL - Custom word list generator",
            category=ToolCategory.PASSWORD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "depth": {"type": "integer", "default": 2},
                    "min_word_length": {"type": "integer", "default": 5},
                    "output_file": {"type": "string", "default": "/tmp/cewl.txt"}
                },
                "required": ["url"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="cewl -d {depth} -m {min_word_length} -w {output_file} {url}",
            tags=["password", "wordlist", "web"]
        ),
        ToolDefinition(
            name="maskprocessor",
            description="Maskprocessor - Generate password candidates from patterns",
            category=ToolCategory.PASSWORD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "mask": {"type": "string"},
                    "output_file": {"type": "string", "default": ""}
                },
                "required": ["mask"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="mp64 {mask} {output_file}",
            tags=["password", "mask", "generator"]
        ),
        ToolDefinition(
            name="hashid_analysis",
            description="HashID - Identify different types of hashes",
            category=ToolCategory.PASSWORD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "hash": {"type": "string"}
                },
                "required": ["hash"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="hashid {hash}",
            tags=["password", "hash", "identification"]
        ),
        ToolDefinition(
            name="pwdump_extraction",
            description="pwdump - Extract password hashes from Windows",
            category=ToolCategory.PASSWORD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "output_file": {"type": "string", "default": "/tmp/pwdump.txt"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="pwdump {target} > {output_file}",
            dangerous=True,
            tags=["password", "windows", "extraction"]
        ),
        ToolDefinition(
            name="chntpw_edit",
            description="chntpw - Edit Windows SAM database",
            category=ToolCategory.PASSWORD_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "sam_file": {"type": "string"},
                    "username": {"type": "string", "default": ""},
                    "action": {"type": "string", "default": "list"}
                },
                "required": ["sam_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="chntpw -u {username} {action} {sam_file}",
            dangerous=True,
            tags=["password", "windows", "sam"]
        )
    ]

    return tools
