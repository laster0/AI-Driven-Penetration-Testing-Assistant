"""
Cryptography Tools
"""

from .types import ToolCategory, ToolDefinition


def get_tools():
    """Return list of cryptography tool definitions"""
    tools = [
        ToolDefinition(
            name="hash_calculator",
            description="Calculate various hash values",
            category=ToolCategory.CRYPTOGRAPHY,
            input_schema={
                "type": "object",
                "properties": {
                    "input_file": {"type": "string"},
                    "hash_types": {"type": "string", "default": "md5,sha1,sha256,sha512"}
                },
                "required": ["input_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="hashalculator -f {input_file} -t {hash_types}",
            tags=["crypto", "hash", "calculation"]
        ),
        ToolDefinition(
            name="openssl_encrypt",
            description="OpenSSL encryption operations - writes output to a file to avoid binary data corruption in JSON responses",
            category=ToolCategory.CRYPTOGRAPHY,
            input_schema={
                "type": "object",
                "properties": {
                    "operation": {"type": "string", "default": "encrypt"},
                    "algorithm": {"type": "string", "default": "aes-256-cbc"},
                    "input_file": {"type": "string"},
                    "key": {"type": "string", "default": ""}
                },
                "required": ["input_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="openssl enc -{operation} -{algorithm} -in {input_file} -out {input_file}.{operation} -k {key}",
            tags=["crypto", "openssl", "encryption"]
        ),
        ToolDefinition(
            name="gnupg_operations",
            description="GPG encryption and signing operations",
            category=ToolCategory.CRYPTOGRAPHY,
            input_schema={
                "type": "object",
                "properties": {
                    "operation": {"type": "string", "default": "encrypt"},
                    "recipient": {"type": "string", "default": ""},
                    "input_file": {"type": "string"}
                },
                "required": ["input_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="gpg --{operation} --recipient {recipient} {input_file}",
            tags=["crypto", "gpg", "encryption"]
        ),
        ToolDefinition(
            name="crypto_analysis",
            description="Cryptographic analysis tools",
            category=ToolCategory.CRYPTOGRAPHY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "full"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="crypto_analysis_operations",
            tags=["crypto", "analysis", "tools"]
        ),
        ToolDefinition(
            name="ssl_tls_analysis",
            description="SSL/TLS cryptographic analysis",
            category=ToolCategory.CRYPTOGRAPHY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "port": {"type": "integer", "default": 443},
                    "analysis_depth": {"type": "string", "default": "full"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="ssl_tls_analysis_operations",
            tags=["crypto", "ssl", "tls"]
        ),
        ToolDefinition(
            name="certificate_analysis",
            description="X.509 certificate analysis",
            category=ToolCategory.CRYPTOGRAPHY,
            input_schema={
                "type": "object",
                "properties": {
                    "certificate_file": {"type": "string"},
                    "analysis_type": {"type": "string", "default": "full"}
                },
                "required": ["certificate_file"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="openssl x509 -in {certificate_file} -text -noout",
            tags=["crypto", "certificate", "x509"]
        ),
        ToolDefinition(
            name="key_extraction",
            description="Cryptographic key extraction and analysis",
            category=ToolCategory.CRYPTOGRAPHY,
            input_schema={
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "key_type": {"type": "string", "default": "all"}
                },
                "required": ["target"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="key_extraction_operations",
            dangerous=True,
            tags=["crypto", "key", "extraction"]
        ),
        ToolDefinition(
            name="certificate_validation",
            description="Certificate chain validation",
            category=ToolCategory.CRYPTOGRAPHY,
            input_schema={
                "type": "object",
                "properties": {
                    "certificate": {"type": "string"},
                    "purpose": {"type": "string", "default": "sslserver"}
                },
                "required": ["certificate"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="openssl verify -purpose {purpose} {certificate}",
            tags=["crypto", "certificate", "validation"]
        ),
        ToolDefinition(
            name="crl_check",
            description="Certificate Revocation List checking",
            category=ToolCategory.CRYPTOGRAPHY,
            input_schema={
                "type": "object",
                "properties": {
                    "certificate": {"type": "string"},
                    "crl_url": {"type": "string", "default": ""}
                },
                "required": ["certificate"]
            },
            output_schema={"type": "object"},
            execution_type="python",
            python_function="crl_check_operations",
            tags=["crypto", "crl", "validation"]
        ),
        ToolDefinition(
            name="ocsp_check",
            description="OCSP (Online Certificate Status Protocol) checking",
            category=ToolCategory.CRYPTOGRAPHY,
            input_schema={
                "type": "object",
                "properties": {
                    "certificate": {"type": "string"},
                    "issuer_certificate": {"type": "string", "default": ""}
                },
                "required": ["certificate"]
            },
            output_schema={"type": "object"},
            execution_type="cli",
            command_template="openssl ocsp -issuer {issuer_certificate} -cert {certificate}",
            tags=["crypto", "ocsp", "validation"]
        )
    ]
    return tools
