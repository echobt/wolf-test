"""
Test file for consolidated review mode verification.
This file contains intentional vulnerabilities for testing Cortex AI code review.
"""
import os
import subprocess
import sqlite3
from typing import Any, Dict

# CRITICAL: Hardcoded API key
API_KEY = "sk-prod-12345-very-secret-key"
DB_PASSWORD = "admin123"

def unsafe_query(user_input: str) -> Dict[str, Any]:
    """SQL Injection vulnerability test."""
    conn = sqlite3.connect(":memory:")
    # CRITICAL: SQL Injection - directly interpolating user input
    query = f"SELECT * FROM users WHERE name = '{user_input}'"
    cursor = conn.execute(query)
    return cursor.fetchone()

def run_command(cmd: str) -> str:
    """Command injection vulnerability test."""
    # CRITICAL: Command injection - shell=True with unsanitized input
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout

def read_file(filename: str) -> str:
    """Path traversal vulnerability test."""
    # HIGH: No path validation
    with open(f"/uploads/{filename}") as f:
        return f.read()

def process_data(data: dict) -> None:
    """Unsafe data handling."""
    # MEDIUM: Using eval with user data
    eval(data.get("code", ""))
    
    # MEDIUM: Logging sensitive info
    print(f"Processing with key: {API_KEY}")

if __name__ == "__main__":
    # Test runs
    print(f"API Key: {API_KEY}")  # MEDIUM: Exposing secrets
    run_command("echo test")
