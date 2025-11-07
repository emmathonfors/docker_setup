import os
import time
import psycopg2
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_db_connection():
    """Create and return a database connection"""
    try:
        conn = psycopg2.connect(
            host=os.getenv('POSTGRES_HOST', 'postgres'),
            port=os.getenv('POSTGRES_PORT', '5432'),
            user=os.getenv('POSTGRES_USER', 'postgres'),
            password=os.getenv('POSTGRES_PASSWORD', 'postgres'),
            database=os.getenv('POSTGRES_DB', 'mydb')
        )
        return conn
    except psycopg2.OperationalError as e:
        print(f"Connection error: {e}")
        return None

def test_connection():
    """Test database connection"""
    print("Attempting to connect to PostgreSQL...")
    
    max_retries = 10
    retry_count = 0
    
    while retry_count < max_retries:
        conn = get_db_connection()
        if conn:
            print("✓ Successfully connected to PostgreSQL!")
            
            # Test query
            cursor = conn.cursor()
            cursor.execute("SELECT version();")
            version = cursor.fetchone()
            print(f"PostgreSQL version: {version[0]}")
            
            # Test creating a table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS test_table (
                    id SERIAL PRIMARY KEY,
                    message TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
            conn.commit()
            print("✓ Test table created successfully!")
            
            # Insert a test record
            cursor.execute("""
                INSERT INTO test_table (message) 
                VALUES ('Hello from Python!')
                RETURNING id, message, created_at;
            """)
            record = cursor.fetchone()
            print(f"✓ Inserted record: ID={record[0]}, Message={record[1]}, Created={record[2]}")
            
            # Query records
            cursor.execute("SELECT * FROM test_table;")
            records = cursor.fetchall()
            print(f"✓ Total records in test_table: {len(records)}")
            
            cursor.close()
            conn.close()
            return True
        else:
            retry_count += 1
            print(f"Connection failed. Retrying... ({retry_count}/{max_retries})")
            time.sleep(2)
    
    print("✗ Failed to connect to PostgreSQL after multiple attempts")
    return False

if __name__ == "__main__":
    test_connection()

