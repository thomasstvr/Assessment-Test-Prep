"""SQLite access. Each process gets a fresh database with two workshops."""
import sqlite3


def connect():
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.executescript("""
        PRAGMA foreign_keys = ON;
        CREATE TABLE workshops (
            code TEXT PRIMARY KEY,
            capacity INTEGER NOT NULL CHECK(capacity > 0)
        );
        CREATE TABLE registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            workshop TEXT NOT NULL REFERENCES workshops(code),
            attendee TEXT NOT NULL,
            state TEXT NOT NULL CHECK(state IN ('confirmed', 'waiting')),
            UNIQUE(workshop, attendee)
        );
        INSERT INTO workshops VALUES ('etl', 2), ('logs', 1);
    """)
    return db


class Store:
    def __init__(self, db):
        self.db = db

    def capacity(self, code):
        row = self.db.execute(
            "SELECT capacity FROM workshops WHERE code = ?", (code,)
        ).fetchone()
        return row["capacity"] if row else None

    def find(self, code, attendee):
        return self.db.execute(
            "SELECT * FROM registrations WHERE workshop = ? AND attendee = ?",
            (code, attendee),
        ).fetchone()

    def roster(self, code):
        return self.db.execute(
            "SELECT * FROM registrations WHERE workshop = ? ORDER BY id", (code,)
        ).fetchall()

    def add(self, code, attendee, state):
        self.db.execute(
            "INSERT INTO registrations(workshop, attendee, state) VALUES (?, ?, ?)",
            (code, attendee, state),
        )

    def remove(self, registration_id):
        self.db.execute("DELETE FROM registrations WHERE id = ?", (registration_id,))

    def promote(self, registration_id):
        self.db.execute(
            "UPDATE registrations SET state = 'confirmed' WHERE id = ?",
            (registration_id,),
        )
