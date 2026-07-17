from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from app.models.favourite import Favourite
from app.models.game import Game  # Импортируем модель игры для выполнения JOIN


class FavouriteService:
    def __init__(self, db):
        self.db = db

    def add_favourite(self, schema) -> Favourite:
        existing_favourite = self.db.query(Favourite).filter(
            Favourite.user_id == schema.user_id,
            Favourite.game_id == schema.game_id
        ).first()

        if existing_favourite:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Эта игра уже добавлена в избранное."
            )

        favourite_game = Favourite(
            game_id=schema.game_id,
            user_id=schema.user_id
        )

        try:
            self.db.add(favourite_game)
            self.db.commit()
            self.db.refresh(favourite_game)
            return favourite_game
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ошибка базы данных: запись уже существует."
            )

    def get_favourites(self, user_id: int) -> list[Game]:
        """
        Получает список всех игр, добавленных конкретным пользователем в избранное.
        Использует JOIN, чтобы вернуть объекты Game, а не просто связи.
        """
        favourite_games = (
            self.db.query(Game)
            .join(Favourite, Game.id == Favourite.game_id)
            .filter(Favourite.user_id == user_id)
            .all()
        )
        return favourite_games
