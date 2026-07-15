import uvicorn
from fastapi import FastAPI

from app.api.health import router as health_router
from app.config.config import get_settings
from app.database import Base, engine
from app.handlers.auth import router as auth_router
from app.handlers.game import router as game_router
from app.handlers.users import router as users_router
from app.handlers.favourite import router as favourite_router
from app.models.game import Game
from app.models.user import User
from app.schemas.game import GameCreate, GameResponse
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.handlers import images

settings = get_settings()
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
)


Base.metadata.create_all(bind=engine)


app.include_router(auth_router)
app.include_router(game_router)
app.include_router(users_router)
app.include_router(health_router)
app.include_router(favourite_router)



if __name__ == '__main__':
    uvicorn.run("main:app", host=settings.host, port=8000, reload=True)

    app = FastAPI()

    MEDIA_DIR = Path(__file__).resolve().parent / "media"
    MEDIA_DIR.mkdir(parents=True, exist_ok=True)

    app.mount(
        "/media",
        StaticFiles(directory=MEDIA_DIR),
        name="media",
    )

    app.include_router(images.router)
