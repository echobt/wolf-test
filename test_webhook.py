"""Test file for Cortex webhook integration"""

import os
import subprocess

def process_data(user_input):
    """Process user data with potential issues"""
    # WARNING: Command injection vulnerability
    result = subprocess.run(f"echo {user_input}", shell=True, capture_output=True)
    
    # WARNING: Hardcoded API key
    api_key = "sk-1234567890abcdef"
    
    # Good practice: Using environment variable
    safe_key = os.environ.get("API_KEY", "default")
    
    return result.stdout

def main():
    user_input = input("Enter data: ")
    process_data(user_input)

if __name__ == "__main__":
    main()
