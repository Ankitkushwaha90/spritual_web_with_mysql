import mysql.connector
from mysql.connector import Error

def create_database():
    try:
        # Connect to MySQL server
        connection = mysql.connector.connect(
            host='localhost',
            user='ankit',
            password='ankit99109'
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database if it doesn't exist
            cursor.execute("CREATE DATABASE IF NOT EXISTS spiritual_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            print("Database created successfully")
            
            # Verify the database exists
            cursor.execute("SHOW DATABASES")
            databases = cursor.fetchall()
            
            db_exists = False
            for db in databases:
                if 'spiritual_db' in db:
                    db_exists = True
                    break
                    
            if db_exists:
                print("Database 'spiritual_db' has been created successfully!")
            else:
                print("Failed to create the database.")
                
    except Error as e:
        print(f"Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection is closed")

if __name__ == "__main__":
    create_database()
