"""
Final test file for consolidated review mode.
Testing that Wolf/Cortex posts a single comprehensive PR comment.
"""
import sqlite3
import subprocess
import os

# CRITICAL: Hardcoded secret
API_KEY = "sk-secret-key-12345"

def sql_injection_vuln(user_id: str):
    """CRITICAL: SQL Injection vulnerability"""
    conn = sqlite3.connect(":memory:")
    query = f"SELECT * FROM users WHERE id = '{user_id}'"
    return conn.execute(query).fetchone()

def command_injection_vuln(cmd: str):
    """CRITICAL: Command injection"""
    return subprocess.run(cmd, shell=True, capture_output=True)

def path_traversal(filename: str):
    """HIGH: Path traversal"""
    with open(f"/uploads/{filename}") as f:
        return f.read()

def weak_hash(password: str):
    """MEDIUM: Weak hashing"""
    import hashlib
    return hashlib.md5(password.encode()).hexdigest()

if __name__ == "__main__":
    print(f"Key: {API_KEY}")  # MEDIUM: Secret exposure
