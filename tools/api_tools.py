"""
API Security Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of API security tool definitions"""
    tools = [
        ToolDefinition(
            name="postman_security",
            description="Postman security testing integration",
            category=ToolCategory.API_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "collection": {"type": "string"},
                    "environment": {"type": "string", "default": ""},
                    "security_tests": {"type": "string", "default": "all"}
                },
                "required": ["collection"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="postman_security_operations",
            tags=["api", "testing", "postman"]
        ),
        ToolDefinition(
            name="swagger_security",
            description="Swagger/OpenAPI security analysis",
            category=ToolCategory.API_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "spec_file": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "full"}
                },
                "required": ["spec_file"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="swagger_security_analysis",
            tags=["api", "swagger", "analysis"]
        ),
        ToolDefinition(
            name="apifuzzer_scan",
            description="API fuzzing tool",
            category=ToolCategory.API_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "api_url": {"type": "string"},
                    "payloads": {"type": "string", "default": ""},
                    "methods": {"type": "string", "default": "GET,POST,PUT,DELETE"}
                },
                "required": ["api_url"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="api_fuzzing_operations",
            tags=["api", "fuzzing", "testing"]
        ),
        ToolDefinition(
            name="soapui_scan",
            description="SoapUI API testing",
            category=ToolCategory.API_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "project_file": {"type": "string"},
                    "test_suite": {"type": "string", "default": ""},
                    "security_test": {"type": "boolean", "default": True}
                },
                "required": ["project_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="testrunner.sh -f {project_file} -s {test_suite} -securityTest {security_test}",
            tags=["api", "soap", "testing"]
        ),
        ToolDefinition(
            name="rest_assured_scan",
            description="REST Assured API security testing",
            category=ToolCategory.API_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "base_url": {"type": "string"},
                    "endpoints": {"type": "string", "default": ""},
                    "auth_type": {"type": "string", "default": "none"}
                },
                "required": ["base_url"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="rest_assured_operations",
            tags=["api", "rest", "testing"]
        ),
        ToolDefinition(
            name="graphql_security",
            description="GraphQL security testing",
            category=ToolCategory.API_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "graphql_url": {"type": "string"},
                    "introspection": {"type": "boolean", "default": True},
                    "injection_tests": {"type": "boolean", "default": True}
                },
                "required": ["graphql_url"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="graphql_security_operations",
            tags=["api", "graphql", "testing"]
        ),
        ToolDefinition(
            name="api_fuzzer_custom",
            description="Custom API fuzzing framework",
            category=ToolCategory.API_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "fuzz_vectors": {"type": "string", "default": ""},
                    "rate_limit": {"type": "integer", "default": 10}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="custom_api_fuzzing",
            tags=["api", "fuzzing", "custom"]
        ),
        ToolDefinition(
            name="jwt_security",
            description="JWT security analysis",
            category=ToolCategory.API_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "jwt_token": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "full"}
                },
                "required": ["jwt_token"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="jwt_security_analysis",
            tags=["api", "jwt", "authentication"]
        ),
        ToolDefinition(
            name="oauth_security",
            description="OAuth security testing",
            category=ToolCategory.API_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "oauth_url": {"type": "string"},
                    "flow_type": {"type": "string", "default": "authorization_code"}
                },
                "required": ["oauth_url"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="oauth_security_operations",
            tags=["api", "oauth", "authentication"]
        ),
        ToolDefinition(
            name="rate_limiting_test",
            description="API rate limiting test",
            category=ToolCategory.API_SECURITY,
            input_schema={
                "type": "object",
                "properties": {
                    "api_url": {"type": "string"},
                    "endpoint": {"type": "string", "default": "/"},
                    "requests_per_second": {"type": "integer", "default": 10}
                },
                "required": ["api_url"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="rate_limiting_operations",
            tags=["api", "rate_limit", "testing"]
        )
    ]

    return tools
