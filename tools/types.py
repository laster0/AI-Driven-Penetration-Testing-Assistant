"""
Shared type definitions for the tool registry
"""

from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, field
from enum import Enum

# Default timeout for all tool executions (can be overridden per-tool)
DEFAULT_TOOL_TIMEOUT_SECONDS = 30


class ToolCategory(Enum):
    """Security tool categories"""
    NETWORK_SECURITY = "network_security"
    WEB_SECURITY = "web_security"
    CLOUD_SECURITY = "cloud_security"
    CONTAINER_SECURITY = "container_security"
    MOBILE_SECURITY = "mobile_security"
    IOT_SECURITY = "iot_security"
    CRYPTOGRAPHY = "cryptography"
    FORENSICS = "forensics"
    OSINT = "osint"
    MALWARE_ANALYSIS = "malware_analysis"
    WIRELESS_SECURITY = "wireless_security"
    SOCIAL_ENGINEERING = "social_engineering"
    PHYSICAL_SECURITY = "physical_security"
    COMPLIANCE = "compliance"
    DEVSECOPS = "devsecops"
    EXPLOITATION = "exploitation"
    POST_EXPLOITATION = "post_exploitation"
    PASSWORD_SECURITY = "password_security"
    RECONNAISSANCE = "reconnaissance"
    VULNERABILITY_SCANNING = "vulnerability_scanning"
    DATABASE_SECURITY = "database_security"
    API_SECURITY = "api_security"
    EMAIL_SECURITY = "email_security"
    FILE_SYSTEM_SECURITY = "file_system_security"
    UTILITY = "utility"


@dataclass
class ToolDefinition:
    """Definition of a security tool"""
    name: str
    description: str
    category: ToolCategory
    input_schema: Dict[str, Any]
    output_schema: Dict[str, Any]
    execution_type: str = "cli"  # cli, python, api
    command_template: Optional[str] = None
    python_function: Optional[Callable] = None
    requires_root: bool = False
    dangerous: bool = False
    timeout: int = DEFAULT_TOOL_TIMEOUT_SECONDS
    dependencies: List[str] = field(default_factory=list)
    examples: List[Dict[str, Any]] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
