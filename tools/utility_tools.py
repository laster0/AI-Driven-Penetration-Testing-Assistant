"""
Utility Tools
Server health and diagnostic tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of utility tool definitions"""
    utility_tools = [
        ToolDefinition(
            name="get_server_health",
            description="Get comprehensive server health status including tool availability, system metrics, telemetry, and error history",
            category=ToolCategory.UTILITY,
            input_schema={
                "type": "object",
                "properties": {},
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="get_server_health_impl",
            tags=["utility", "health", "diagnostics"]
        ),
        ToolDefinition(
            name="get_telemetry",
            description="Get detailed execution telemetry including success rate, average execution time, and command statistics",
            category=ToolCategory.UTILITY,
            input_schema={
                "type": "object",
                "properties": {},
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="get_telemetry_impl",
            tags=["utility", "telemetry", "diagnostics"]
        ),
        ToolDefinition(
            name="get_cache_stats",
            description="Get cache statistics including hit rate, size, and eviction count",
            category=ToolCategory.UTILITY,
            input_schema={
                "type": "object",
                "properties": {},
                "required": []
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="get_cache_stats_impl",
            tags=["utility", "cache", "diagnostics"]
        )
    ]

    return utility_tools
