from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.game import Game
from app.repositories.game_repository import GameRepository
from app.schemas.game import GameCreate, GameUpdate


class GameService:

    def __init__(self, db: Session):
        self.repository = GameRepository(db)

    def create_game(self, schema: GameCreate) -> Game:
        game = Game(
            Name=schema.Name,
            Genre=schema.Genre,
            Description=schema.Description,
            Number_top=schema.Number_top,
            Count_likes=schema.Count_likes,
            Outhour=schema.Outhour,

        )

        return self.repository.create(game)

    def get_games(self) -> list[type[Game]]:
        return self.repository.get_all()

    def get_game(self, game_id: int) -> Game:
        game = self.repository.get_by_id(game_id)

        if game is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Game not found",
            )

        return game

    def update_game(
            self,
            game_id: int,
            schema: GameUpdate,
    ) -> Game:

        game = self.get_game(game_id)

        if schema.Name is None and schema.Outhour is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="At least one field must be provided",
            )

        if schema.Name is not None:
            game.Name = schema.Name

        if schema.Outhour is not None:
            game.Outhour = schema.Outhour

        return self.repository.update(game)

    def delete_game(self, game_id: int) -> None:
        game = self.get_game(game_id)

        self.repository.delete(game)

    def get_game(self):
        pass
