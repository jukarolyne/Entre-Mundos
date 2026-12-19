from fastapi import APIRouter, HTTPException

router = APIRouter()

@router.get("/api/stories")
def get_stories(search: str = None, genre: str = None, author: str = None):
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

# trecho variavel - path parameters
@router.get("/api/stories/{story_id}")
def get_story(story_id: int):
    stories = load_stories()
    for story in stories:
        if story["id"] == story_id:
            return story

    raise HTTPException(
        status_code=404,
        detail="História não encontrada!")


