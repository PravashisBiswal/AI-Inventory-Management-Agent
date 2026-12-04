import sqlite3

#DATABASE  CONNECTION
def connect_db():
     conn=sqlite3.connect("inventory.db")
     return conn
#CREATE NOTES TABLE
def create_table():
     conn=connect_db()
     cursor=conn.cursor()

     cursor.execute("""
             CREATE TABLE IF NOT EXISTS products (
     
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 name TEXT NOT NULL,
                 price REAL NOT NULL,
                 quantity INTEGER NOT NULL,
                 min_stock INTEGER NOT NULL
     
             )
         """)



     conn.commit()
     conn.close()
create_table()
