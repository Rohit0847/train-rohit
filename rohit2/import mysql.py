import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host ="local host",
        user ="root",
        password ="admin",
        database ="employeedb"
    )
    
    if connection.is_connected():
        Cursor = connection.cursor()
        insert_query ="""insert into departments (dept_id, dept_name) values (%s, %s)"""
        Cursor.execute(insert_query)

except Error as e:
    print("Error while connecting to MySQL", e)
finally:
    if 'connection' in locals() and connection.is_connected():
        Cursor.close()
        connection.close()
        
insert_query ="""insert into departments(dept_id, dept_name) values (%s, %s)"""