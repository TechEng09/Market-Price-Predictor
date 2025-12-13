import mysql.connector

def get_db_connection():
    """Returns a connection to the MySQL database"""
    conn = mysql.connector.connect(
        host="",
        user="",
        password="",
        database=""
    )
    return conn


def create_users_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            first_name VARCHAR(50) NOT NULL,
            last_name VARCHAR(50) NOT NULL,
            email VARCHAR(100) NOT NULL UNIQUE,
            gender ENUM('Male','Female') NOT NULL,
            phone VARCHAR(15) NOT NULL,
            password VARCHAR(255) NOT NULL,
            state VARCHAR(50) NOT NULL,
            address VARCHAR(255) NOT NULL,
            profile_pic VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()
