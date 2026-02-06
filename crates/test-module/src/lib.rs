//! Test module for Cortex AI code review demonstration
//!
//! This module contains intentional issues for code review testing.

use std::collections::HashMap;
use std::process::Command;
use std::fs::File;
use std::io::{Read, Write};

/// Configuration struct for the test service
pub struct TestConfig {
    pub api_key: String,
    pub database_url: String,
    pub max_connections: u32,
}

impl TestConfig {
    /// Creates a new TestConfig with hardcoded defaults
    /// 
    /// WARNING: This contains security issues for testing
    pub fn new() -> Self {
        // SECURITY ISSUE: Hardcoded credentials
        Self {
            api_key: "sk-test-hardcoded-api-key-12345".to_string(),
            database_url: "postgres://admin:password123@localhost/mydb".to_string(),
            max_connections: 100,
        }
    }
    
    /// Load config from environment with fallback
    pub fn from_env() -> Self {
        Self {
            api_key: std::env::var("API_KEY").unwrap_or("default-key".to_string()),
            database_url: std::env::var("DATABASE_URL").unwrap_or_default(),
            max_connections: std::env::var("MAX_CONN")
                .ok()
                .and_then(|s| s.parse().ok())
                .unwrap_or(10),
        }
    }
}

/// Process user input without proper validation
pub fn process_user_input(user_input: &str) -> Result<String, Box<dyn std::error::Error>> {
    // SECURITY ISSUE: Command injection vulnerability
    let output = Command::new("sh")
        .arg("-c")
        .arg(format!("echo {}", user_input))
        .output()?;
    
    Ok(String::from_utf8_lossy(&output.stdout).to_string())
}

/// Read file from user-provided path
pub fn read_user_file(path: &str) -> Result<String, std::io::Error> {
    // SECURITY ISSUE: Path traversal vulnerability
    let mut file = File::open(path)?;
    let mut contents = String::new();
    file.read_to_string(&mut contents)?;
    Ok(contents)
}

/// SQL query builder without parameterization
pub fn build_query(table: &str, user_id: &str) -> String {
    // SECURITY ISSUE: SQL injection vulnerability
    format!("SELECT * FROM {} WHERE user_id = '{}'", table, user_id)
}

/// Handle API requests with weak error handling
pub fn handle_api_request(data: HashMap<String, String>) -> Result<(), String> {
    // ISSUE: Silent error swallowing
    let result = data.get("key").ok_or("Missing key");
    if result.is_err() {
        // Silent failure - should log or return error properly
        return Ok(());
    }
    
    // ISSUE: Unwrap without proper error handling
    let value = data.get("value").unwrap();
    
    println!("Processing: {}", value);
    Ok(())
}

/// Memory-inefficient string concatenation
pub fn inefficient_concat(items: &[String]) -> String {
    // PERFORMANCE ISSUE: O(n^2) string concatenation
    let mut result = String::new();
    for item in items {
        result = result + &item + ", ";
    }
    result
}

/// Better version using iterator
pub fn efficient_concat(items: &[String]) -> String {
    items.join(", ")
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_config_creation() {
        let config = TestConfig::new();
        assert!(!config.api_key.is_empty());
    }
    
    // ISSUE: Test uses unwrap without error message
    #[test]
    fn test_query_builder() {
        let query = build_query("users", "123");
        assert!(query.contains("123"));
    }
}
