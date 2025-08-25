import sqlite3
import os

def create_db():
    try:
        db_path = os.path.abspath(r'ims.db')
        print(f"Database path: {db_path}")
        con = sqlite3.connect(db_path)
        cur = con.cursor()

        # Creating employee table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS employee(
                eid INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT,
                gender TEXT,
                contact TEXT,
                dob TEXT,
                doj TEXT,
                pass TEXT,
                utype TEXT,
                address TEXT,
                salary TEXT
            )
        """)
        con.commit()
        
        # Creating supplier table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS supplier(
                invoice INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                contact TEXT,
                desc TEXT
            )
        """)
        con.commit()

        # Creating category table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS category(
                cid INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT
            )
        """)
        con.commit()

        # Creating products table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS products(
                pid INTEGER PRIMARY KEY AUTOINCREMENT,
                supplier TEXT,
                category TEXT,
                name TEXT,
                price TEXT,
                qty TEXT,
                status TEXT
            )
        """)
        con.commit()

        cur.execute(""" 
        CREATE TABLE IF NOT EXISTS audit (
        aid INTEGER PRIMARY KEY AUTOINCREMENT,
        eid INTEGER NOT NULL,
        login_time TEXT,
        logout_time TEXT
        );

    """)
        con.commit()

        print("Tables created successfully!")
    except sqlite3.Error as e:
        print(f"Error occurred: {e}")
    finally:
        if 'con' in locals():
            con.close()

create_db()
