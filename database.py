import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="python_user",
        password="123456",
        database="company_db"
    )

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INT AUTO_INCREMENT PRIMARY KEY,
        first_name VARCHAR(50),
        last_name VARCHAR(50),
        age INT,
        department VARCHAR(100),
        salary DECIMAL(10,2),
        employee_type VARCHAR(20),
        managed_department VARCHAR(100)
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()