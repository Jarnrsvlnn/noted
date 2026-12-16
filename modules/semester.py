def create_table(cursor) -> None:
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS semesters (
            id INTEGER PRIMARY KEY,
            semester_name TEXT NOT NULL,
        )
    """)

def insert_data(cursor, values) -> None:
    cursor.execute("INSERT INTO semesters (semester_name) VALUES (?)", values)

def insert_default_semesters(cursor):
    semesters = [
        ("1st Semester",),
        ("2nd Semester",)
    ]

    insert_data(cursor, semesters)

def get_all(cursor):
    cursor.execute("SELECT * FROM semesters")

    return cursor.fetchall()        