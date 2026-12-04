import sqlite3
from langchain.tools import tool


@tool
def add_product(name: str, price: float, quantity: int, min_stock: int):
    """Add a new product to the inventory database."""

    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO products (name, price, quantity, min_stock) VALUES (?, ?, ?, ?)",
        (name, price, quantity, min_stock)
    )

    conn.commit()
    conn.close()

    return f"Product {name} added successfully."