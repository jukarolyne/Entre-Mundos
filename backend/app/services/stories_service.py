# responsável pelas operações relacionadas às histórias

from ..repositories import stories_repository

#listar histórias
def get_all_stories(search=None, genre=None, author=None):
    return stories_repository.get_all_stories(search=search, genre=genre, author=author)

#consultar uma história
def get_story_by_id(story_id):
    return stories_repository.get_story_by_id(story_id)

#cadastrar uma história
def create_story(story_data: dict):
    return stories_repository.create_story(story_data)

#atualizar uma história
def update_story(story_id: int, story_data: dict):
    return stories_repository.update_story(story_id=story_id, story_data=story_data)

def delete_story(story_id: int):
    return stories_repository.delete_story(story_id)

