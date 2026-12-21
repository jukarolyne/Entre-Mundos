import sqlite3
from pathlib import Path

base_dir = Path(__file__).resolve().parents[3]
database_dir = base_dir / "database"

database_dir.mkdir(parents=True, exist_ok=True)
DATABASE_PATH = database_dir / "entre-mundos.db"

def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    #acessar os resultados pelo nome das colunas e utiliza indices
    connection.row_factory = sqlite3.Row 
    return connection

if __name__ == "__main__":
    connection = get_connection()
    print("Conexão com SQLite realizada!")
    connection.close()
