import sqlite3
import pandas as pd

db = 'myDB.sqlite'

conn = sqlite3.connect(db)

cursor = conn.cursor()

cursor.execute
  CREATE TABLE IF NOT EXISTS products(
    id INTEGER PROMARY KEYS
    name TEXT NOT NULL
    price REAL NOT NULL
  )""")

cursor.execute(""" INSERT INTO products(name,price)VALUES('Iphone 17 pro',175000,75)""")
cursor.execute(""" INSERT INTO products(name,price)VALUES('Samsung Galaxy S23',150000)""")

conn.commit()

df = pd.read_sql_query("SELECT * FROM products", conn)

print(df)

conn.close()



