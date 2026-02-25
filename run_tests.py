#!/usr/bin/env python
import subprocess
import os
import sys
from datetime import datetime
import json

def run_tests():
    """Run all tests and save results with timestamps"""
    
    # Set environment variables for security fixes
    env = os.environ.copy()
    env["API_KEY"] = "test_api_key_from_env"
    env["DB_PASSWORD"] = "test_db_password_from_env"
    env["PYTHONPATH"] = "issue_fixed"
    
    # Timestamp for log files
    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    
    log_file = os.path.join(log_dir, f"test_results_{timestamp}.txt")
    json_log = os.path.join(log_dir, f"test_results_{timestamp}.json")
    
    # Setup test database
    print("Setting up test database...")
    setup_result = subprocess.run(
        [sys.executable, "setup_db.py"],
        capture_output=True,
        text=True,
        env=env,
        cwd="issue_fixed"
    )
    print(setup_result.stdout)
    if setup_result.stderr:
        print("Setup errors:", setup_result.stderr)
    
    # Run pytest on the tests folder
    print("Running tests...")
    test_start = datetime.now()
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short", "--json-report", f"--json-report-file={json_log}"],
        capture_output=True,
        text=True,
        env=env,
        cwd="issue_fixed"
    )
    test_end = datetime.now()
    duration = (test_end - test_start).total_seconds()
    
    # Save test results
    with open(log_file, "w") as f:
        f.write(f"Test Run: {timestamp}\n")
        f.write(f"Duration: {duration:.2f} seconds\n")
        f.write("=" * 80 + "\n\n")
        f.write("STDOUT:\n")
        f.write(result.stdout)
        f.write("\n\nSTDERR:\n")
        f.write(result.stderr)
        f.write("\n\nReturn Code: ")
        f.write(str(result.returncode))
    
    # Print summary
    print("\n" + "=" * 80)
    print(f"Test Results Log: {log_file}")
    print(f"JSON Report: {json_log}")
    print("=" * 80)
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    
    return result.returncode

if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)
