# Test file with intentional security issues for Cortex code review

import os
import subprocess

def execute_command(user_input):
    # Security issue: Command injection vulnerability
    result = subprocess.run(user_input, shell=True, capture_output=True)
    return result.stdout

def get_user_data(user_id):
    # Security issue: SQL injection vulnerability
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return query

def read_file(filename):
    # Security issue: Path traversal vulnerability  
    with open(filename, 'r') as f:
        return f.read()

def authenticate(password):
    # Security issue: Hardcoded password
    if password == "admin123":
        return True
    return False
