def create_table(cursor) -> None:
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY,
            semester_id INTEGER NOT NULL,
            subject_name TEXT NOT NULL,
            FOREIGN KEY (semester_id)
                REFERENCES semester(id)
        ) 
    """)

def insert_data(values, cursor) -> None:
    cursor.executemany("INSERT INTO subjects (semester_id, subject_name) VALUES (?, ?)", values)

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
        raise ValueError("Invalid Column")
    
    cursor.execute(f"UPDATE subjects SET {column} = ? WHERE id = ?", (new_value, subject_id),)