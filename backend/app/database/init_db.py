from backend.app.database.connection import get_connection

def create_tables():
    connection = get_connection()

    try:
        cursor = connection.cursor()
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS stories(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                genre TEXT NOT NULL,
                author TEXT NOT NULL,
                readtime TEXT,
                image TEXT,
                imageAlt TEXT,
                excerpt TEXT,
                fulltext TEXT
            );"""
        )
        connection.commit()
        print("Tabela stories criada com sucesso!")

    finally:
        connection.close()

if __name__ == "__main__":
    create_tables()

