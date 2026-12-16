def create_table(cursor) -> None:
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS grades (
            id INTEGER PRIMARY KEY,
            subject_id INTEGER NOT NULL,
            gwa REAL,
            FOREIGN KEY (subject_id)
                REFERENCES subjects(id)
        )
    """)