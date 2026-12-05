import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

# Connect to MySQL database
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="reeya@2005",
    database="university_db"
)

if connection.is_connected():
        print("Database Connected Successfully!")

        cursor = connection.cursor()
        
try:
    if connection.is_connected():
        print("Database Connected Successfully!")

        cursor = connection.cursor(buffered=True)

        # ################ Insert new students ########

        # insert_query = """
        #     INSERT INTO Students
        #     (student_id, student_name, gender, city, dept_id, admission_year)
        #     VALUES (%s, %s, %s, %s, %s, %s)
        # """
        # values = [
        #     (116, "Atharv", "Male", "Mumbai", 3, 2026),
        #     (117, "Om", "Male", "Pune", 1, 2026),
        #     (118, "Arya", "Female", "Mumbai", 3, 2026)
        # ]
        # cursor.executemany(insert_query, values)
        # connection.commit()
        # print("Students inserted successfully!")

        # ################ Update row #####################

        # query = "UPDATE Students SET city = 'Mumbai' WHERE student_id = 100"
        # cursor.execute(query)
        # connection.commit()

        # ################ Delete row #####################

        # query = "DELETE FROM Enrollments WHERE student_id = 101"
        # cursor.execute(query)
        # connection.commit()

        # ################ Fetch with WHERE ###############

        print("\n--- Students from Mumbai ---")
        cursor.execute("SELECT * FROM Students WHERE city = 'Mumbai'")

        for data in cursor.fetchall():
            print(data)

        # ################ Order By #######################

        print("\n--- Students Ordered by Name ---")
        cursor.execute("SELECT * FROM Students ORDER BY student_name ASC")

        for row in cursor.fetchall():
            print(row)

        # ################ Join ###########################

        print("\n--- Students & Their Departments (INNER JOIN) ---")

        join_query = """
            SELECT Students.student_id,
                Students.student_name,
                Departments.dept_name,
                Departments.hod
            FROM Students
            INNER JOIN Departments
            ON Students.dept_id = Departments.dept_id
        """

        cursor.execute(join_query)

        for row in cursor.fetchall():
            print(row)

        # ################ Display all tables #############

        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()

        for table in tables:
            table_name = table[0]
            print("\n", table_name)

            # Display all records from each table
            cursor.execute(f"SELECT * FROM {table_name}")

            # Get column names
            columns = [col[0] for col in cursor.description]
            print(" | ".join(columns))
            print("-" * 60)

            # Get all records
            rows = cursor.fetchall()

            for row in rows:
                print(" | ".join(str(value) for value in row))

            if not rows:
                print("No data found!")

except Error as e:
    print(f"Error occurred - {e}")

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()
        print("\nDatabase Connection Closed!") 
        
