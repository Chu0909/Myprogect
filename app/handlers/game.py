from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
# Внимание: если вы будете возвращать ORM-модели напрямую,
# FastAPI сам конвертирует их в GameResponse благодаря response_model
from app.schemas.game import GameCreate, GameResponse, GameUpdate
from app.services.game_service import GameService

router = APIRouter(
    prefix="/games",
    tags=["games"],
)

# Фабрика для получения сервиса
def get_game_service(
    db: Session = Depends(get_db),
) -> GameService:
    return GameService(db)


@router.post(
    "/",
    response_model=GameResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_game(
    schema: GameCreate,
    # ИСПРАВЛЕНО: убраны лишние скобки () внутри Depends
    service: GameService = Depends(get_game_service),
):
    # ИСПРАВЛЕНО: переименовано в create_game для соответствия вашему сервису
    return service.create_game(schema)


@router.get(
    "/",
    response_model=list[GameResponse],
)
def get_games(
    # ИСПРАВЛЕНО: заменено с неименованного BookService на get_game_service
    service: GameService = Depends(get_game_service),
):
    return service.get_game()


@router.get(
    "/{game_id}",  # ИСПРАВЛЕНО: book_id изменен на game_id
    response_model=GameResponse,  # ИСПРАВЛЕНО: BookResponse изменен на GameResponse
)
def get_game(
    game_id: int,
    service: GameService = Depends(get_game_service),
):
    # ИСПРАВЛЕНО: вызов метода приведен к сущности game
    return service.get_game(game_id)


@router.patch(
    "/{game_id}",
    response_model=GameResponse,
)
def update_game(
    game_id: int,
    schema: GameUpdate,  # ИСПРАВЛЕНО: BookUpdate изменен на GameUpdate
    service: GameService = Depends(get_game_service),
):
    return service.update_game(game_id, schema)


@router.delete(
    "/{game_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_game(
    game_id: int,
    service: GameService = Depends(get_game_service),
) -> None:
    service.delete_game(game_id)