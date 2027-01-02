import json
import os
import sqlite3
from pathlib import Path


class Database:
    def __init__(self):
        default_path = (
            Path(__file__).resolve().parent.parent
            / "instance"
            / "library.db"
        )
        self.path = Path(os.getenv("LIBRARY_DB_PATH", str(default_path)))
        self.path.parent.mkdir(parents=True, exist_ok=True)

        self.users = {}
        self.books = {}
        self.loans = []

        self._initialize()

    def _connect(self):
        return sqlite3.connect(self.path)

    def _initialize(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS library_state (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    payload TEXT NOT NULL
                )
            """)
            row = conn.execute(
                "SELECT payload FROM library_state WHERE id = 1"
            ).fetchone()

        if row:
            state = json.loads(row[0])
            self.users = state.get("users", {})
            self.books = state.get("books", {})
            self.loans = state.get("loans", [])
        else:
            self._seed_initial_data()
            self._import_backup()
            self.save()

    def _seed_initial_data(self):
        self.users = {
            "U101": {
                "user_id": "U101",
                "name": "Alice Johnson",
                "email": "alice@university.edu",
                "role": "Student",
                "active_loans": 0
            },
            "U102": {
                "user_id": "U102",
                "name": "Dr. Robert Smith",
                "email": "robert.smith@university.edu",
                "role": "Faculty",
                "active_loans": 0
            }
        }

        self.books = {
            "B001": {
                "book_id": "B001",
                "title": "Cloud Native DevOps Architecture",
                "author": "Linus Torvalds",
                "isbn": "978-0134685991",
                "total_copies": 5,
                "available_copies": 5
            },
            "B002": {
                "book_id": "B002",
                "title": "Continuous Delivery Principles",
                "author": "Jez Humble & David Farley",
                "isbn": "978-0321601919",
                "total_copies": 3,
                "available_copies": 3
            }
        }
        self.loans = []

    def _import_backup(self):
        backup = Path.home() / "library-project-backup"

        for filename, key in (
            ("users.json", "users"),
            ("books.json", "books")
        ):
            path = backup / filename
            if not path.exists():
                continue

            try:
                data = json.loads(path.read_text())
                records = data.get(key, [])
                target = self.users if key == "users" else self.books

                for record in records:
                    record_id = record.get(
                        "user_id" if key == "users" else "book_id"
                    )
                    if record_id:
                        target[record_id] = record
            except (ValueError, OSError):
                print(f"Could not import backup: {path}")

    def save(self):
        payload = json.dumps({
            "users": self.users,
            "books": self.books,
            "loans": self.loans
        })

        with self._connect() as conn:
            conn.execute("""
                INSERT INTO library_state (id, payload)
                VALUES (1, ?)
                ON CONFLICT(id) DO UPDATE SET payload = excluded.payload
            """, (payload,))

    def clear(self):
        self.users.clear()
        self.books.clear()
        self.loans.clear()
        self.save()

    def reset(self):
        self._seed_initial_data()
        self.save()


db = Database()
