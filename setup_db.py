import sqlite3
import os

def setup_test_db():
    """Create test database with sample data"""
    db_path = "users.db"
    
    # Remove existing db if it exists
    if os.path.exists(db_path):
        os.remove(db_path)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            email TEXT
        )
    """)
    
    # Insert test users
    cursor.execute("INSERT INTO users (username, email) VALUES ('alice', 'alice@example.com')")
    cursor.execute("INSERT INTO users (username, email) VALUES ('bob', 'bob@example.com')")
    
    conn.commit()
    conn.close()
    print("Test database created successfully")

if __name__ == "__main__":
    setup_test_db()
