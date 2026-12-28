import sqlite3
import pandas as pd

conn = sqlite3.connect('cities.db')

conn.execute("DROP TABLE IF EXISTS City;")

conn.execute("""
CREATE TABLE City (
    City_ID INTEGER PRIMARY KEY,
    City_Name TEXT NOT NULL,
    Country TEXT NOT NULL,
    Population INTEGER,
    Is_Capital TEXT DEFAULT 'No'
);
""")
conn.commit()
print("Table created successfully.")

conn.execute("INSERT INTO City VALUES (1, 'Tokyo', 'Japan', 13960000, 'Yes');")
conn.execute("INSERT INTO City VALUES (2, 'Nairobi', 'Kenya', 42970000, 'Yes');")
conn.execute("INSERT INTO City VALUES (3, 'Mumbai', 'India', 28667658, 'No');")
conn.execute("INSERT INTO City VALUES (4, 'Sao Paulo', 'Brazil', 12325232, 'No');")
conn.execute("INSERT INTO City VALUES (5, 'London', 'UK', 9541000, 'Yes');")
conn.execute("INSERT INTO City (City_ID, City_Name, Country) VALUES (6, 'Sydney', 'Australia');")
conn.commit()
print("Data inserted successfully.")

cities = pd.read_sql("SELECT * FROM City;", conn)
print(cities)

print("\n --- Testing PRIMARY KEY ---")
try:
    conn.execute("INSERT INTO City VALUES (1, 'Cairo', 'Egypt', 21323000, 'Yes');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:", e)
    print("City_Id i already belong to Tokyo - PRIMARY KEY must be unique.")

print("\n --- Testing NOT NULL ---")
try:
    conn.execute("INSERT INTO City VALUES (7,'Berlin', NULL, 3645080, 'Yes');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:", e)
    print("Country is NOT NULL - every row must provide a country value.")

print("\n --- Testing UNIQUE ---")
try:
    conn.execute("INSERT INTO City VALUES (8, 'Tokyo', 'Japan', 99999, 'NO');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:", e)
    print("City_Name is UNIQUE - 'TOKYO is alredy in the table.')

          