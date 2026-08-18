import mysql.connector

conn = mysql.connector.connect(
    host="localhost", 
    user="username", 
    password="password", 
    database="python_lab"
)
cursor = conn.cursor()

# UPDATE
cursor.execute("UPDATE users SET email = %s WHERE name = %s", 
               ("shivank.new@email.com", "Shivank Yadav"))
conn.commit()
print(f"{cursor.rowcount} record(s) updated")

# DELETE
cursor.execute("DELETE FROM users WHERE name = %s", ("Shivank Yadav",))
conn.commit()
print(f"{cursor.rowcount} record(s) deleted")

cursor.close()
conn.close()
