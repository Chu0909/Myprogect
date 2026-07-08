from fastapi import FastAPI

from app.database import Base, engine

from app.api.health import router as health_router
from app.config.config import get_settings
from fastapi import FastAPI

from app.database import Base, engine
from app.handlers.game import router as books_router
from app.models import game
from app.models.game import Game


settings = get_settings()


app = FastAPI(
title=settings.app_name,
version=settings.app_version,
debug=settings.debug,
)


app.include_router(health_router)

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {
"message": f"{settings.app_name} is running",
}

from app.schemas.game import GameCreate, GameResponse

@app.post("/books", response_model=GameResponse)
def create_book(book: GameCreate):
    return {
    "id": 1,
    "title": game.Name,
    "author": game.Outhour,
    "genre": game.Genre,

    }



app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(books_router)


@app.get("/")
def root():
    return {"message": "Hello World"}


























