from fastapi import APIRouter, HTTPException
from app.services import stories_service
from app.schemas.stories import StoryResponse

router = APIRouter()

@router.get("/api/stories", response_model=list[StoryResponse])
def get_stories(search: str | None = None, genre: str | None = None, author: str | None = None):
    return stories_service.get_all_stories(search=search, genre=genre, author=author)

# trecho variavel - path parameters
@router.get("/api/stories/{story_id}", response_model=StoryResponse)
def get_story(story_id: int):
    story = stories_service.get_story_by_id(story_id)
    if story is None:
        raise HTTPException(
            status_code=404,
            detail="História não encontrada!")
    return story

