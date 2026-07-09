import uvicorn
from fastapi import FastAPI

from app.api.health import router as health_router
from app.config.config import get_settings
from app.database import Base, engine
from app.handlers.auth import router as auth_router
from app.handlers.game import router as game_router
from app.handlers.users import router as users_router
from app.models.game import Game
from app.models.user import User
from app.schemas.game import GameCreate, GameResponse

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



@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": f"{settings.app_name} is running"}



@app.post("/game", response_model=GameResponse)
def create_game(game: GameCreate):
    return {
        "id": 1,
        "Name": game.Name,
        "Genre": game.Genre,
        "Description": game.Description,
        "Number_top": game.Number_top,
        "Count-Likes": game.Count_likes,
        "Outhour": game.Outhour,


    }


if __name__ == '__main__':
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)































