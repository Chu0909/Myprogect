from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.favourit import FavouritesCreate
from app.schemas.game import GameUpdate, GameCreate
from app.services.game_service import GameService
from app.services.favourits_service import FavouriteService

router = APIRouter(
    prefix="/Favourite",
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
        schema: FavouritesCreate,
        service: FavouriteService = Depends(favourite_service),
):
    return service.add_favourite(schema)


