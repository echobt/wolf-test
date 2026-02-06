"""
Comprehensive Security Test File for Wolf/Cortex AI Code Review

This file contains various security vulnerabilities and code quality issues
to test the full capabilities of the Wolf AI code review system.
"""
import os
import sys
import sqlite3
import subprocess
import pickle
import hashlib
import random
import tempfile
import urllib.request
from typing import Optional, Dict, Any


# =============================================================================
# CRITICAL VULNERABILITIES
# =============================================================================

# [CRITICAL] Hardcoded credentials
DATABASE_URL = "postgres://admin:SuperSecretP@ssw0rd123!@prod-db.company.com:5432/production"
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
API_TOKEN = "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"


def sql_injection_vulnerability(user_input: str) -> list:
    """[CRITICAL] SQL Injection - Direct string concatenation in query"""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    # Dangerous: User input directly in SQL query
    query = f"SELECT * FROM users WHERE username = '{user_input}'"
    cursor.execute(query)
    return cursor.fetchall()


def command_injection_vulnerability(command: str) -> str:
    """[CRITICAL] Command Injection - User input passed to shell"""
    # Dangerous: User input executed as shell command
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout


def insecure_deserialization(data: bytes) -> Any:
    """[CRITICAL] Insecure Deserialization - Pickle with untrusted data"""
    # Dangerous: Unpickling untrusted data can execute arbitrary code
    return pickle.loads(data)


def code_execution_vulnerability(code: str) -> Any:
    """[CRITICAL] Code Execution - Eval with user input"""
    # Dangerous: User input directly executed
    return eval(code)


# =============================================================================
# HIGH SEVERITY VULNERABILITIES
# =============================================================================

def path_traversal_vulnerability(filename: str) -> bytes:
    """[HIGH] Path Traversal - No validation on file path"""
    # Dangerous: User can traverse directories with ../
    base_path = "/var/uploads"
    full_path = os.path.join(base_path, filename)
    with open(full_path, "rb") as f:
        return f.read()


def ssrf_vulnerability(url: str) -> str:
    """[HIGH] SSRF - No URL validation"""
    # Dangerous: User can access internal network resources
    response = urllib.request.urlopen(url)
    return response.read().decode()


def insecure_temp_file() -> str:
    """[HIGH] Insecure Temp File - Predictable filename"""
    # Dangerous: Predictable temp file name allows symlink attacks
    temp_path = f"/tmp/myapp_{os.getpid()}.tmp"
    with open(temp_path, "w") as f:
        f.write("sensitive data")
    return temp_path


def weak_random_token() -> str:
    """[HIGH] Weak Random - Using random instead of secrets"""
    # Dangerous: random module is not cryptographically secure
    token = ''.join([chr(random.randint(65, 90)) for _ in range(32)])
    return token


# =============================================================================
# MEDIUM SEVERITY ISSUES
# =============================================================================

def weak_hash_algorithm(password: str) -> str:
    """[MEDIUM] Weak Hash - MD5 for password hashing"""
    # Dangerous: MD5 is cryptographically broken for passwords
    return hashlib.md5(password.encode()).hexdigest()


def insecure_ssl_context():
    """[MEDIUM] SSL Verification Disabled"""
    import ssl
    # Dangerous: SSL certificate verification disabled
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    return context


def debug_print_secrets(config: Dict[str, str]) -> None:
    """[MEDIUM] Secret Exposure - Logging sensitive data"""
    # Dangerous: Secrets in logs
    print(f"DEBUG: API Key = {config.get('api_key')}")
    print(f"DEBUG: Database URL = {config.get('database_url')}")


def assert_based_validation(user_data: dict) -> bool:
    """[MEDIUM] Assert in Production - Assertions can be disabled"""
    # Dangerous: Assertions are removed with -O flag
    assert 'username' in user_data, "Missing username"
    assert len(user_data['username']) > 0, "Empty username"
    return True


# =============================================================================
# LOW SEVERITY ISSUES
# =============================================================================

def missing_type_hints(data):
    """[LOW] Missing Type Hints - No return type annotation"""
    result = []
    for item in data:
        if item:
            result.append(str(item))
    return result


def magic_numbers_usage() -> dict:
    """[LOW] Magic Numbers - Unexplained numeric literals"""
    return {
        'timeout': 30,
        'max_retries': 3,
        'buffer_size': 8192,
        'threshold': 0.75,
    }


def broad_exception_handler() -> Optional[str]:
    """[LOW] Broad Exception - Catching all exceptions"""
    try:
        return do_something_risky()
    except Exception:
        # Bad practice: Catching all exceptions hides bugs
        return None


def unused_imports_and_variables():
    """[LOW] Unused Code - Imports and variables never used"""
    unused_var = "This is never used"
    local_unused = 42
    return "Done"


# =============================================================================
# CODE QUALITY ISSUES
# =============================================================================

def overly_complex_function(data: list, flag1: bool, flag2: bool, flag3: bool) -> dict:
    """[INFO] High Complexity - Function doing too many things"""
    result = {}
    if flag1:
        if flag2:
            if flag3:
                for item in data:
                    if item > 0:
                        result[str(item)] = item * 2
                    elif item < 0:
                        result[str(item)] = item * -1
                    else:
                        result[str(item)] = 0
            else:
                result = {str(i): i for i in data if i > 0}
        else:
            result = {str(i): i * 2 for i in data}
    else:
        result = {}
    return result


def duplicate_code_block_1(items: list) -> int:
    """[INFO] Code Duplication - Similar to duplicate_code_block_2"""
    total = 0
    for item in items:
        if item > 0:
            total += item * 2
        else:
            total += item
    return total


def duplicate_code_block_2(items: list) -> int:
    """[INFO] Code Duplication - Similar to duplicate_code_block_1"""
    total = 0
    for item in items:
        if item > 0:
            total += item * 2
        else:
            total += item
    return total


def do_something_risky() -> str:
    """Helper function"""
    return "risky operation"


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    # CRITICAL: Exposing secrets in output
    print(f"Database: {DATABASE_URL}")
    print(f"AWS Key: {AWS_ACCESS_KEY}")
    
    # Example vulnerable usage
    user_input = sys.argv[1] if len(sys.argv) > 1 else "test"
    sql_injection_vulnerability(user_input)
    command_injection_vulnerability(user_input)
