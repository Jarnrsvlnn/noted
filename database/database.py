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