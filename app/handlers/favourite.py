from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.favourite import FavouriteCreate
from app.schemas.game import GameUpdate, GameCreate
from app.services.game_service import GameService
from app.services.favourite_service import FavouriteService

router = APIRouter(
    prefix="/favourite",
    tags=["favourite"],
)


def favourite_service(
        db: Session = Depends(get_db),
) -> FavouriteService:
    return FavouriteService(db)


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def add_favourite(
        schema: FavouriteCreate,
        service: FavouriteService = Depends(favourite_service),
):
    return service.add_favourite(schema)


