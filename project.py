import sqlite3
from database.database import establish_connection, close_connection, table_exists
from modules.subjects import create_table, insert_data, get_all

try:
    connection, cursor = establish_connection("subjects.db")

    if not table_exists(connection, "subjects"):  
        create_table(cursor)

    subjects = []

    # ask the user for subject values
    while True:
        semester = input("Input current semester: ")

        if semester.casefold() == "1st Semester":
            semester_id = 1
        else: 
            semester_id = 2

        subject = input("Enter subject name: ")
        subjects.append((semester_id, subject))

        is_continue = input("Add another? (Y/n): ")

        if is_continue.casefold() == "n":
            break

    insert_data(subjects, cursor)

    print(get_all(cursor))
    
except sqlite3.Error as error:
    print(f"Database Error: {error}")
finally:
    connection.commit()
    close_connection(connection, cursor)