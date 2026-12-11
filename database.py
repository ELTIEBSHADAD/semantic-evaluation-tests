
import sqlite3

DATABASE_NAME = "evaluation_history.db"


def create_database():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS evaluations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            evidence TEXT,
            claim TEXT,
            verdict TEXT,
            confidence REAL
        )
    """)

    connection.commit()
    connection.close()


def save_evaluation(date, evidence, claim, verdict, confidence):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO evaluations
        (date, evidence, claim, verdict, confidence)
        VALUES (?, ?, ?, ?, ?)
    """, (date, evidence, claim, verdict, confidence))

    connection.commit()
    connection.close()


def get_all_evaluations():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM evaluations
    """)

    records = cursor.fetchall()

    connection.close()

    return records


if __name__ == "__main__":

    create_database()

    save_evaluation(
        "2026-12-09 07:00:00",
        "The company was founded in 2020.",
        "The company was founded in 2022.",
        "contradicted",
        0.9996
    )

    print("Evaluation saved successfully!")

    records = get_all_evaluations()

    print("\nSaved Evaluations:")

    for record in records:
        print(record)

