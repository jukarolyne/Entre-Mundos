from fastapi import APIRouter

router = APIRouter()

genres = {"genres": ["Fantasia", "Sobrenatural", "Terror"]}

@router.get("/api/genres/")
def get_genres():
    return genres
