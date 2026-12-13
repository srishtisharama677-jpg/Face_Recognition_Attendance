
import sqlite3
from pathlib import Path
from contextlib import closing

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "attendance.db"


def initialize_database():

    try:
        with closing(sqlite3.connect(DB_PATH)) as conn:

            with conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS attendance (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        date TEXT NOT NULL,
                        time TEXT NOT NULL
                    )
                """)

                # Prevent duplicate attendance for the same person on the same day
                conn.execute("""
                    CREATE UNIQUE INDEX IF NOT EXISTS idx_unique_attendance
                    ON attendance(name, date)
                """)

        print("Attendance database initialized successfully!")
        print("Duplicate attendance prevention enabled.")

    except sqlite3.IntegrityError:
        print(
            "Database contains duplicate attendance records. "
            "Please resolve them before adding the unique index."
        )

    except sqlite3.Error as error:
        print(f"Database error: {error}")


if __name__ == "__main__":
    initialize_database()
