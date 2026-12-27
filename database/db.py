import sqlite3
import csv
import os
def create_connection():
    return sqlite3.connect("database/dowry_gifts.db")


def create_table():
    connection = create_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS survey_responses (
            id INTEGER PRIMARY KEY AUTOINCREMENT
        )
    """)

    required_columns = [
        "marital_status",
        "age_group",
        "dowry_prevalence",
        "gifts_vs_dowry",
        "expensive_gift_expectations",
        "financial_pressure",
        "personal_experience",
        "reasons_for_dowry",
        "solutions",
        "additional_comments",
        "response_date"
    ]

    existing_columns = [
        row[1] for row in
        connection.execute("PRAGMA table_info(survey_responses)")
    ]

    for column in required_columns:
        if column not in existing_columns:
            if column == "response_date":
                connection.execute(
                    "ALTER TABLE survey_responses ADD COLUMN "
                    "response_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP"
                )
            else:
                connection.execute(
                    f"ALTER TABLE survey_responses ADD COLUMN {column} TEXT"
                )

    connection.commit()
    connection.close()
def import_csv():
    csv_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "data",
"Dowry_or_Gifts_Survey_Responses - Form Responses 1 (1).csv"    )

    connection = create_connection()
    connection.execute("DELETE FROM survey_responses")

    with open(csv_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)

        next(reader)  # Skip headings

        for row in reader:
            connection.execute("""
                INSERT INTO survey_responses (
                    response_date,
                    marital_status,
                    age_group,
                    dowry_prevalence,
                    gifts_vs_dowry,
                    expensive_gift_expectations,
                    financial_pressure,
                    personal_experience,
                    reasons_for_dowry,
                    solutions,
                    additional_comments
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, row)

    connection.commit()
    connection.close()

    print("Survey responses imported successfully!")

if __name__ == "__main__":
    create_table()
    import_csv()
    print("Database setup completed!")