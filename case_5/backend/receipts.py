from datetime import date
from psycopg.cursor import Cursor
from pydantic import BaseModel, Field
import sqlite3
from pathlib import Path

DATABASE: Path = Path("data/receipts.db")

class Item(BaseModel):
    name: str
    price: int = Field(description='Whole rupiah for this line: 45.000 is 45000') # ? info for the llm to understand


class Receipt(BaseModel):
    shop: str
    day: date
    items: list[Item]
    total: int = Field(description='The final amount paid: the TOTAL line, after delivery fee and discount. Not the subtotal. Whole rupiah')

def connect() -> sqlite3.Connection:
    DATABASE.parent.mkdir(exist_ok=True)
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row  # ? rows with names, not only numbers
    db.execute("CREATE TABLE IF NOT EXISTS receipt (id INTEGER PRIMARY KEY, shop TEXT, day TEXT, total INTEGER)")
    db.execute("CREATE TABLE IF NOT EXISTS item (receipt_id INTEGER, name TEXT, price INTEGER)")
    return db

def save(receipt: Receipt) -> None:
    with connect() as db:  # ? saves for real at the end of this block
        new = db.execute(
            "INSERT INTO receipt (shop, day, total) VALUES (?, ?, ?)", (receipt.shop, str(receipt.day), receipt.total)
        )
        for item in receipt.items:
            db.execute("INSERT INTO item VALUES (?, ?, ?)", (new.lastrowid, item.name, item.price))

# ? ai 'tool' for finding food
def find_food(start: str, end: str, food: str = "") -> list[dict]:
    rows = connect().execute(
        "SELECT day, shop, name, price FROM item JOIN receipt ON receipt.id = item.receipt_id "
        "WHERE day BETWEEN ? AND ? AND name LIKE ? ORDER BY day",
        (start, end, f"%{food}%"),
    )
    return [dict(row) for row in rows]

# ? ai 'tool' for calculadting speend
def total_spent(start: str, end: str) -> int:
    row = connect().execute("SELECT sum(total) AS total FROM receipt WHERE day BETWEEN ? AND ?", (start, end)).fetchone()
    return row["total"] or 0
