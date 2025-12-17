import sqlite3
import os
from datetime import datetime


class Database:
    def __init__(self, path: str = "inventory.db"):
        self.path = path
        need_init = not os.path.exists(self.path)
        self.conn = sqlite3.connect(self.path)
        if need_init:
            self._init_db()

    def _init_db(self):
        cur = self.conn.cursor()
        cur.execute(
            """
            CREATE TABLE items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                barcode TEXT UNIQUE,
                name TEXT,
                quantity INTEGER DEFAULT 0,
                location TEXT,
                description TEXT,
                created_at TEXT
            )
            """
        )
        self.conn.commit()

    def add_item(self, barcode: str, name: str, quantity: int = 1, location: str = "", description: str = ""):
        cur = self.conn.cursor()
        now = datetime.utcnow().isoformat()
        try:
            cur.execute(
                "INSERT OR REPLACE INTO items (barcode, name, quantity, location, description, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (barcode, name, quantity, location, description, now),
            )
            self.conn.commit()
            return True
        except sqlite3.Error:
            return False

    def remove_item_by_barcode(self, barcode: str):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM items WHERE barcode = ?", (barcode,))
        self.conn.commit()
        return cur.rowcount

    def list_items(self):
        cur = self.conn.cursor()
        cur.execute("SELECT id, barcode, name, quantity, location, description, created_at FROM items ORDER BY id DESC")
        rows = cur.fetchall()
        items = []
        for r in rows:
            items.append(
                {
                    "id": r[0],
                    "barcode": r[1],
                    "name": r[2],
                    "quantity": r[3],
                    "location": r[4],
                    "description": r[5],
                    "created_at": r[6],
                }
            )
        return items

    def get_item_by_barcode(self, barcode: str):
        cur = self.conn.cursor()
        cur.execute("SELECT id, barcode, name, quantity, location, description, created_at FROM items WHERE barcode = ?", (barcode,))
        r = cur.fetchone()
        if not r:
            return None
        return {
            "id": r[0],
            "barcode": r[1],
            "name": r[2],
            "quantity": r[3],
            "location": r[4],
            "description": r[5],
            "created_at": r[6],
        }
