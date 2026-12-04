import sqlite3
from langchain.tools import tool

@tool
def update_stock(name: str, quantity: int):
    """Update the stock quantity of an existing product."""

    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE products SET quantity = ? WHERE name = ?",
        (quantity, name)
    )

    conn.commit()

    conn.close()

    return f"Stock updated successfully for {name}."