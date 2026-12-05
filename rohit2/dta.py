import mysql.connector
from mysql.connector import Error

try:

    connection=mysql.connector.connect(
        host="localhost",
                port=3306,
                username="root",
                password="reeya@2005",
                auth_plugin="caching_sha2_password")

    cursor=connection.cursor()
    cursor.execute("CREATE DATABASE sample")
    print("Database created successful")

    


except Error as e:
    print(f"Error Occured : {e}")   


finally:
    if 'cursor' in locals():
        cursor.close()


    if 'connection' in locals() and connection.is_connected():
        connection.close()