from fastapi import APIRouter, HTTPException, status
from ..services import stories_service
from ..schemas.stories import StoryResponse, StoryCreate, StoryUpdate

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

@router.post("/api/stories", response_model=StoryResponse, status_code=status.HTTP_201_CREATED)
def create_story(story: StoryCreate):
    return stories_service.create_story(story.model_dump())

@router.put("/api/stories/{story_id}", response_model=StoryResponse)
def replace_story(story_id: int, story: StoryCreate):
    updated_story = stories_service.update_story(story_id=story_id, story_data=story.model_dump())

    if updated_story is None:
        raise HTTPException(status_code=404, detail="História não encontrada!")

    return updated_story

@router.patch("/api/stories/{story_id}", response_model=StoryResponse)
def partially_update_story(story_id: int, story: StoryUpdate):
    story_data = story.model_dump(exclude_unset=True)

    if not story_data:
        raise HTTPException(status_code=400, detail="Informe pelo menos um campo para atualizar")

    updated_story = stories_service.update_story(story_id=story_id, story_data=story_data)

    if updated_story is None:
        raise HTTPException(status_code=404, detail="História não encntrada")

    return updated_story

@router.delete("/api/stories/{story_id}")
def delete_story(story_id: int):
    deleted = stories_service.delete_story(story_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="História não encontrada!")

    return {"message": "Historia excluída com sucesso!"}
