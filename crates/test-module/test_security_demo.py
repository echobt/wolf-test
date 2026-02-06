"""
Security demonstration module for Cortex AI code review testing.
Contains intentional vulnerabilities for testing purposes.
"""

import os
import subprocess
import sqlite3
import pickle
import hashlib
import yaml
from typing import Any, Dict

# SECURITY ISSUE: Hardcoded secret
API_SECRET = "super_secret_api_key_12345"
DATABASE_PASSWORD = "admin123"

class UserService:
    """Service for user management with security vulnerabilities."""
    
    def __init__(self, db_path: str = ":memory:"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
    
    def find_user(self, username: str) -> Dict[str, Any]:
        """
        Find user by username.
        
        SECURITY ISSUE: SQL injection vulnerability
        """
        cursor = self.conn.cursor()
        # Vulnerable to SQL injection
        query = f"SELECT * FROM users WHERE username = '{username}'"
        cursor.execute(query)
        return cursor.fetchone()
    
    def authenticate(self, username: str, password: str) -> bool:
        """
        Authenticate user with password.
        
        SECURITY ISSUE: Weak password hashing
        """
        # Using MD5 is cryptographically weak
        password_hash = hashlib.md5(password.encode()).hexdigest()
        user = self.find_user(username)
        if user:
            return user[2] == password_hash
        return False
    
    def execute_command(self, user_command: str) -> str:
        """
        Execute a shell command.
        
        SECURITY ISSUE: Command injection
        """
        # Dangerous: shell=True with user input
        result = subprocess.run(
            user_command, 
            shell=True, 
            capture_output=True, 
            text=True
        )
        return result.stdout
    
    def load_config(self, config_data: bytes) -> Dict[str, Any]:
        """
        Load configuration from serialized data.
        
        SECURITY ISSUE: Insecure deserialization
        """
        # Pickle is vulnerable to code execution
        return pickle.loads(config_data)
    
    def parse_yaml_config(self, yaml_content: str) -> Dict[str, Any]:
        """
        Parse YAML configuration.
        
        SECURITY ISSUE: Unsafe YAML loading
        """
        # yaml.load without Loader is unsafe
        return yaml.load(yaml_content)
    
    def read_user_file(self, filename: str) -> str:
        """
        Read file specified by user.
        
        SECURITY ISSUE: Path traversal
        """
        # No path validation
        with open(f"/data/uploads/{filename}", "r") as f:
            return f.read()


class PaymentProcessor:
    """Payment processing with security issues."""
    
    def __init__(self):
        # SECURITY ISSUE: Debug mode enabled
        self.debug = True
        self.log_payments = True
    
    def process_payment(self, card_number: str, amount: float) -> bool:
        """
        Process credit card payment.
        
        SECURITY ISSUE: Sensitive data logging
        """
        if self.debug:
            # Logging sensitive payment data
            print(f"Processing payment: Card={card_number}, Amount={amount}")
        
        # Simulate payment processing
        return True
    
    def generate_token(self) -> str:
        """
        Generate authentication token.
        
        SECURITY ISSUE: Weak random generation
        """
        import random
        # random.randint is not cryptographically secure
        return str(random.randint(100000, 999999))


def eval_user_expression(expr: str) -> Any:
    """
    Evaluate user expression.
    
    SECURITY ISSUE: Code injection via eval
    """
    return eval(expr)


def connect_to_db() -> sqlite3.Connection:
    """
    Connect to database.
    
    SECURITY ISSUE: Credentials in code
    """
    return sqlite3.connect(
        f"postgresql://admin:{DATABASE_PASSWORD}@localhost/production"
    )


if __name__ == "__main__":
    # Demo usage
    service = UserService()
    print(f"Secret: {API_SECRET}")  # SECURITY ISSUE: Logging secrets
