# responsável pelas operações relacionadas às histórias

import json
from pathlib import Path

base_dir = Path(__file__).resolve().parents[3]
json_file = base_dir / "data" / "stories.json"

def load_stories():
    with open(json_file, "r", encoding="utf-8") as file:
        return json.load(file)

def get_all_stories(search: str = None, genre: str = None, author: str = None):
    stories = load_stories()
    results = []

    for story in stories:
        combinar_search = (search is None
                or search.lower() in story["title"].lower()) # titulo combina com pesquisa?

        combinar_genre = (genre is None
                        or story["genre"].lower() == genre.lower()) #genero combina com pesquisa?
        
        combinar_author = (author is None
                        or author.lower() in story["author"].lower()) #author combina com pesquisa?

        if combinar_search and combinar_genre and combinar_author:
            results.append(story) # só se atender às três condições

    return results

def get_story_by_id(story_id):
    stories = load_stories()
    for story in stories:
        if story["id"] == story_id:
            return story
    return None

