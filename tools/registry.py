"""Build the active registry from the extracted category modules."""

from .types import ToolCategory, ToolDefinition
from . import (
    network_tools,
    web_tools,
    osint_tools,
    password_tools,
    reconnaissance_tools,
    vulnerability_tools,
    utility_tools,
    api_tools,
    cloud_tools,
    container_tools,
    database_tools,
    forensics_tools,
    mobile_security_tools,
    iot_security_tools,
    cryptography_tools,
    malware_analysis_tools,
    wireless_security_tools,
    social_engineering_tools,
    devsecops_tools,
    physical_security_tools,
    compliance_tools,
    exploitation_tools,
    post_exploitation_tools,
    file_system_security_tools,
    email_security_tools,
)


def _build_registry() -> dict:
    registry = {}
    for module in (
        network_tools,
        web_tools,
        osint_tools,
        password_tools,
        reconnaissance_tools,
        vulnerability_tools,
        utility_tools,
        api_tools,
        cloud_tools,
        container_tools,
        database_tools,
        forensics_tools,
        mobile_security_tools,
        iot_security_tools,
        cryptography_tools,
        malware_analysis_tools,
        wireless_security_tools,
        social_engineering_tools,
        devsecops_tools,
        physical_security_tools,
        compliance_tools,
        exploitation_tools,
        post_exploitation_tools,
        file_system_security_tools,
        email_security_tools,
    ):
        for tool in module.get_tools():
            if tool.name in registry:
                raise ValueError(
                    f"Duplicate tool name '{tool.name}' — already defined, "
                    f"now redefined by {module.__name__}"
                )
            registry[tool.name] = tool
    return registry


TOOL_REGISTRY = _build_registry()
