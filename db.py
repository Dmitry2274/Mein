import sqlite3 as sqll
def init_db():
    try:
        connection = sqll.connect("DB.db")
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                age INTEGER NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)
        connection.commit()
    except Exception as e:
        print(f"Чет сломалось в базе {e}")
    finally:
        connection.close()
        


def add_user(name, age, email):
    connection = sqll.connect("DB.db")
    cursor = connection.cursor()
    try: 
        cursor.execute(
         "INSERT INTO users (name, age, email) VALUES (?, ?, ?)",
        (name, age, email)
     )
        connection.commit()
    finally:
        connection.close() 
    return "Запись успешно создана"