"""
Database Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of database security tool definitions"""
    tools = [
        ToolDefinition(
            name="sqlmap_database",
            description="SQLMap database security testing",
            category=ToolCategory.DATABASE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "dbms": {"type": "string", "default": ""},
                    "technique": {"type": "string", "default": ""},
                    "level": {"type": "integer", "default": 1}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="sqlmap -u {target} --dbms={dbms} --technique={technique} --level={level}",
            dangerous=True,
            tags=["database", "sql_injection", "testing"]
        ),
        ToolDefinition(
            name="nosql_injection",
            description="NoSQL injection testing",
            category=ToolCategory.DATABASE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "database_type": {"type": "string", "default": "mongodb"},
                    "payloads": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="nosql_injection_operations",
            dangerous=True,
            tags=["database", "nosql", "injection"]
        ),
        ToolDefinition(
            name="db_sweep",
            description="Database security scanner",
            category=ToolCategory.DATABASE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "scan_type": {"type": "string", "default": "vulnerability"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="dbsweep --target {target} --scan-type {scan_type}",
            tags=["database", "scanner", "security"]
        ),
        ToolDefinition(
            name="impacket_mssql",
            description="Impacket MSSQL security tools",
            category=ToolCategory.DATABASE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "username": {"type": "string", "default": ""},
                    "password": {"type": "string", "default": ""},
                    "action": {"type": "string", "default": "query"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="impacket_mssql_operations",
            dangerous=True,
            tags=["database", "mssql", "windows"]
        ),
        ToolDefinition(
            name="metasploit_database",
            description="Metasploit database modules",
            category=ToolCategory.DATABASE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "db_type": {"type": "string", "default": "mysql"},
                    "exploit": {"type": "string", "default": ""}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="metasploit_database_operations",
            dangerous=True,
            tags=["database", "metasploit", "exploitation"]
        ),
        ToolDefinition(
            name="mysql_audit",
            description="MySQL security audit",
            category=ToolCategory.DATABASE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "host": {"type": "string"},
                    "username": {"type": "string", "default": "root"},
                    "audit_type": {"type": "string", "default": "comprehensive"}
                },
                "required": ["host"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="mysql_security_audit",
            tags=["database", "mysql", "audit"]
        ),
        ToolDefinition(
            name="postgresql_audit",
            description="PostgreSQL security audit",
            category=ToolCategory.DATABASE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "host": {"type": "string"},
                    "username": {"type": "string", "default": "postgres"},
                    "audit_type": {"type": "string", "default": "comprehensive"}
                },
                "required": ["host"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="postgresql_security_audit",
            tags=["database", "postgresql", "audit"]
        ),
        ToolDefinition(
            name="mongodb_audit",
            description="MongoDB security audit",
            category=ToolCategory.DATABASE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "host": {"type": "string"},
                    "port": {"type": "integer", "default": 27017},
                    "audit_type": {"type": "string", "default": "comprehensive"}
                },
                "required": ["host"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="mongodb_security_audit",
            tags=["database", "mongodb", "audit"]
        ),
        ToolDefinition(
            name="redis_audit",
            description="Redis security audit",
            category=ToolCategory.DATABASE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "host": {"type": "string"},
                    "port": {"type": "integer", "default": 6379},
                    "password": {"type": "string", "default": ""}
                },
                "required": ["host"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="redis_security_audit",
            tags=["database", "redis", "audit"]
        ),
        ToolDefinition(
            name="elasticsearch_audit",
            description="Elasticsearch security audit",
            category=ToolCategory.DATABASE_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "host": {"type": "string"},
                    "port": {"type": "integer", "default": 9200},
                    "audit_type": {"type": "string", "default": "comprehensive"}
                },
                "required": ["host"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="elasticsearch_security_audit",
            tags=["database", "elasticsearch", "audit"]
        )
    ]

    return tools
