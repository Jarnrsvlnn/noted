def create_table(cursor) -> None:
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY,
            subject_name TEXT NOT NULL,
            grade INTEGER
        ) 
    """)

def insert_data(values, cursor) -> None:
    cursor.execute("INSERT INTO subjects (subject_name, grade) VALUES (?, ?)", values)

def get_all(cursor):
    cursor.execute("SELECT * FROM subjects")

    return cursor.fetchall()

def get_some(cursor, column, value):
    cursor.execute(f"SELECT * FROM subjects WHERE {column} = ?", (value,))

    return cursor.fetchall()

def get_row(cursor, subject_name):
    cursor.execute(f"SELECT 1 FROM subjects WHERE subject_name = ?", (subject_name,))

    return cursor.fetchone()

def delete_data(cursor, subject_id) -> None:
    cursor.execute("DELETE FROM subjects WHERE id = ?", (subject_id,))

def update_subject(cursor, subject_id, column, new_value) -> None:
    updatable = ["subject_name", "grade"]

    if column not in updatable:
        raise ValueError("Invalid column name")
    
    cursor.execute(f"UPDATE subjects SET {column} = ? WHERE id = ?", (new_value, subject_id),)