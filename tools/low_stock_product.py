import sqlite3
from langchain.tools import tool

@tool
def low_stock_products():
    """Find products whose stock is below the minimum stock level."""

    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name, quantity, min_stock FROM products WHERE quantity < min_stock"
    )

    products = cursor.fetchall()

    conn.close()

    return products