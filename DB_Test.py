"""
# test code to connecet to database

"""


import pyodbc as pydb
import pandas as pd


# Define your connection parameters
server = 'localhost\SQLEXPRESS'       # e.g., 'localhost\SQLEXPRESS'
database = 'temp'
userid = "sa"
pwd = "Nomi@1963"
# Construct the connection string
conn_str = (
    f"DRIVER={{SQL Server}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    f"UID={userid};"
    f"PWD={pwd};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

# Connect to the database
db_conn = pydb.connect(conn_str)

# Using pandas to get data in dataframe
sql = "select ID, Name, COUNT(Course) AS courses from courses group by ID, Name HAVING COUNT(Course) > 1"
sql = "select * from courses"
courses = pd.read_sql(sql, db_conn)
print(courses)

# Using cursor to fetch data
db_cursor = db_conn.cursor()

sql = "select ID, Name, COUNT(Course) AS courses from courses group by ID, Name HAVING COUNT(Course) = 1"
db_cursor.execute(sql)
rows = db_cursor.fetchall()
print(rows)
for row in rows:
    print(row)

# 6. Clean up resources
db_cursor.close()
db_conn.close()