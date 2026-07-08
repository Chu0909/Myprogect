from fastapi import FastAPI

from app.database import Base, engine

from app.api.health import router as health_router
from app.config.config import get_settings
from fastapi import FastAPI

from app.database import Base, engine
from app.handlers.book import router as books_router
from app.models.book import Book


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

from app.schemas.book import BookCreate, BookResponse

@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate):
    return {
    "id": 1,
    "title": book.title,
    "author": book.author,
    "year": book.year,

    }



app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(books_router)


@app.get("/")
def root():
    return {"message": "Hello World"}


























