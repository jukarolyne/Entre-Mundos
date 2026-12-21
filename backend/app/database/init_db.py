from .connection import get_connection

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
                readtime TEXT NOT NULL,
                image TEXT NOT NULL,
                imageAlt TEXT NOT NULL,
                excerpt TEXT NOT NULL,
                fulltext TEXT NOT NULL
            );"""
        )
        connection.commit()
        print("Tabela stories criada com sucesso!")

    finally:
        connection.close()

if __name__ == "__main__":
    create_tables()

