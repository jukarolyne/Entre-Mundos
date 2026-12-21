# http://127.0.0.1:8000/docs/
# http://127.0.0.1:8000/redoc/
# uvicorn backend.app.main:app --reload

from fastapi import FastAPI
from .routers import stories, genres, about

# representa o backend -> onde fica as rotas e configs da api
app = FastAPI(
    title="Entre Mundos API",
    description="API para gerenciamento de histórias",
    version="1.0.0")

# primeira rota
@app.get("/") # endpoint que responde requisicoes get no endereco raiz
def home(): #funcao executada quando acessa o endpoint
    return {"message": "Bem-vindo à API do Entre Mundos!"} #retorno de dados do cliente em json

app.include_router(stories.router)
app.include_router(genres.router)
app.include_router(about.router)
