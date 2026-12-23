import mysql.connector
from private import *

conn = mysql.connector.connect(user=user, password=password)
cursor = conn.cursor()
# cursor.execute("DROP DATABASE IF EXISTS RESULTS_CUSTOM ")
# cursor.execute("CREATE DATABASE IF NOT EXISTS RESULTS_CUSTOM;")
cursor.execute("USE RESULTS_CUSTOM;")
# cursor.execute(f"""
#     CREATE TABLE TIME_RECORD (
#     DATASET varchar(64) NOT NULL PRIMARY KEY,
#     TIME float NOT NULL);""")

table_name = "time_record"
origin_dbs = ['test', 'test22', 'test333', 'test4444']


cursor.execute(f"SELECT * FROM {table_name};")
time_records = []
for row in cursor:
    time_records.append(row)

print(time_records)
print(len(time_records))
conn.commit()
cursor.close()