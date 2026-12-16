def create_table(cursor) -> None:
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assessment_categories (
            id INTEGER PRIMARY KEY,
            subject_id INTEGER NOT NULL,
            category_name TEXT NOT NULL,
            weight REAL,
            FOREIGN KEY (subject_id)
                REFERENCES subjects(id)
        )
    """)

def insert_data(cursor, value) -> None:
    valid_categories = [
        "Activity", "Performance Task", "Quiz", "Exam"
    ]

    if value not in valid_categories:
        raise ValueError("Invalid category")

    cursor.execute("INSERT INTO assessment_categories (category_name) VALUES (?)", (value,))

def update_category(cursor, category_id, column, new_value) -> None:
    updatable = ["category_name", "weight"]

    if column not in updatable:
        raise ValueError("Invalid Column")

    cursor.execute(f"UPDATE assessment_categories SET {column} = ? WHERE id = ?", (new_value, category_id),)