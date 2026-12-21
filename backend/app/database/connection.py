import sqlite3
from pathlib import Path

base_dir = Path(__file__).resolve().parents[3]
database_dir = base_dir / "database"

database_dir.mkdir(exist_ok=True)
database_path = database_dir / "entre_mundos.sqlite3"

def get_connection():
    connection = sqlite3.connect(database_path)
    #acessar os resultados pelo nome das colunas e utiliza indices
    connection.row_factory = sqlite3.Row 
    return connection

if __name__ == "__main__":
    connection = get_connection()
    print("Conexão com SQLite realizada!")
    connection.close()
