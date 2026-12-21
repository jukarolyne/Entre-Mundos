# concentra as operacoes SQL relacionadas às histórias
from ..database.connection import get_connection

#get
def get_all_stories(search: str = None, genre: str = None, author: str = None):
    connection = get_connection()

    try:
        query = "SELECT * FROM stories WHERE 1=1" #condicao sempre verdadeira
        params = []

        if search:
            query += " AND title LIKE ?"
            params.append(f"%{search}%")

        if genre:
            query += " AND genre LIKE ?"
            params.append(f"%{genre}%")

        if author:
            query += " AND author LIKE ?"
            params.append(f"%{author}%") 

        cursor = connection.cursor()
        cursor.execute(query, params)

        stories = cursor.fetchall() # recupera TODOS os registros
        return [dict(story) for story in stories]

    finally:
        connection.close() 

def get_story_by_id(story_id):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM stories WHERE id=?", (story_id,))

        story = cursor.fetchone() # recupera APENAS UM registro

        return dict(story) if story else None

    finally:
        connection.close()

#post
def create_story(story_data: dict): 
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""INSERT INTO stories (
        title, genre, author, readtime, image, imageAlt, excerpt, fulltext)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",

        (story_data["title"], story_data["genre"], story_data["author"],
         story_data["readtime"], story_data["image"], story_data["imageAlt"],
         story_data["excerpt"], story_data["fulltext"]))

        connection.commit()
        story_id = cursor.lastrowid
        return get_story_by_id(story_id)

    finally:
        connection.close()

# put e patch
def update_story(story_id: int, story_data: dict):
    connection = get_connection()

    try:
        cursor = connection.cursor()
        fields = [] #constroi os campos

        for field, value in  story_data.items():
            fields.append(f"{field} = ?")

        values = list(story_data.values())

        #atualiza só o registro de interesse
        query = f"""UPDATE stories SET {", ".join(fields)} WHERE id = ?"""

        values.append(story_id)
        cursor.execute(query, values)

        connection.commit()

        if cursor.rowcount == 0:
            return None
        return get_story_by_id(story_id)
    
    finally:
        connection.close()

#detete
def delete_story(story_id: int):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = "DELETE FROM stories WHERE id = ?"

        cursor.execute(query, (story_id,))

        connection.commit()

        if cursor.rowcount == 0:
            return False
        return True
    
    finally:
        connection.close()
