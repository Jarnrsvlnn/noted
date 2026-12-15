import sqlite3

subjects_data = [
    ("DCIT 21", 95),
    ("COSC50", 87),
    ("GNED 07", 89)
]

subjects_column = [
    "id INTEGER PRIMARY KEY",
    "subject_name TEXT NOT NULL",
    "grade INTEGER"
]

def establish_connection(db):
    connection = sqlite3.connect(db)
    cursor = connection.cursor()

    return connection, cursor

def close_connection(connection, cursor) -> None:
    cursor.close()
    connection.close()

def table_exists(connection, table):
    query = """
        SELECT 1 FROM sqlite_master
        WHERE type = 'table'
            AND name = ? COLLATE NOCASE
        LIMIT 1
    """

    result = connection.execute(query, (table,)).fetchone()

    return result is not None

def create_table(table_name, values, cursor) -> None:
    columns = ", ".join(values)

    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            {columns}
        ) 
    """)

def insert_data(table_name, columns, values, cursor):
    column_names = ", ".join(columns)
    placeholders = ", ".join(["?"] * len(columns))

    cursor.executemany(f"INSERT INTO {table_name} ({column_names}) VALUES ({placeholders})", values)

def get_all(table_name, cursor):
    cursor.execute(f"SELECT * FROM {table_name}")

    return cursor.fetchall()

try:
    # establish the connection to the database
    connection, cursor = establish_connection("subjects.db")

    if not table_exists(connection, "subjects"):
        create_table("subjects", subjects_column, cursor)

    insert_data("subjects", ["subject_name", "grade"], subjects_data, cursor)

    # select all elements from the subjects table
    rows = get_all("subjects", cursor)

    connection.commit()
    print(rows)
    
except sqlite3.Error as error:
    print(f"Database Error: {error}")

finally:
    close_connection(connection, cursor)