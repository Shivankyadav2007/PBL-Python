import mysql.connector

# Connection example (adjust credentials as needed)
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="student_user",
        password="student_pass",
        database="python_lab"
    )
    if conn.is_connected():
        print("Connected to MySQL database")
except mysql.connector.Error as e:
    print(f"Error connecting to MySQL: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        conn.close()
        print("MySQL connection closed")
