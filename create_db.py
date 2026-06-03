import mysql.connector

# create Database
conn = mysql.connector.connect(host="localhost", user="root", password="12345")
cur = conn.cursor()
cur.execute("CREATE DATABASE IF NOT EXISTS salessqlpythondb")
print("Database created: salessqlpythondb")
conn.close()

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345",
    database="salessqlpythondb"
)
cur = conn.cursor()

# create Table
cur.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    product varchar(100),
    price int
)
""")

conn.commit()
conn.close()

print("Table created: sales")

