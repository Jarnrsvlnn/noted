import sqlite3

subjects = [
    ("DCIT 21", 95),
    ("COSC50", 87),
    ("GNED 07", 89)
]

def table_exists(connection, table):
    query = """
        SELECT 1 FROM sqlite_master
        WHERE type = 'table'
            AND name = ? COLLATE NOCASE
        LIMIT 1
    """

    result = connection.execute(query, (table,)).fetchone()

    return result is not None

try:
    # establish the connection to the database
    connection = sqlite3.connect("subjects.db")
    
    # establish connection with sql commands
    cursor = connection.cursor()

    # create the subjects table
    if not table_exists(connection, "subjects"):
        cursor.execute("""
            CREATE TABLE subjects (
                id INTEGER PRIMARY KEY, 
                subject_name TEXT, 
                marks INTEGER
            )
            """)

    # insert data into the subjects table
    cursor.executemany("INSERT INTO subjects (subject_name, marks) VALUES (?, ?)", subjects)

    # select all elements from the subjects table
    cursor.execute(
        "SELECT * FROM subjects"    
    )

    rows = cursor.fetchall()

    connection.commit()
    print(rows)
    
except sqlite3.Error as error:
    print(f"Database Error: {error}")

finally:
    cursor.close()
    connection.close()
