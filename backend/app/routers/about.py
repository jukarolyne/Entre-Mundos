from fastapi import APIRouter

router = APIRouter()

@router.get("/api/about/")
def get_about():
    return {"name": "Entre Mundos",
            "description": "Histórias para depois do anoitecer",
            "version": "1.0.0"}
