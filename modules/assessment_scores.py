def create_table(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assessment_scores (
            id INTEGER PRIMARY KEY,
            assessment_category_id INTEGER NOT NULL,
            assessment_name TEXT NOT NULL,
            score INTEGER,
            total_score INTEGER NOT NULL,
            FOREIGN KEY (assessment_category_id)
                REFERENCES assessment_categories(id)
        )
    """)

def insert_data(cursor, values) -> None:
    cursor.execute("INSERT INTO assessment_scores (assessment_name, score) VALUES (?, ?)", values)