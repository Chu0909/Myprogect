from app.models.game import Game


class FavouriteService:

    def __init__(self, repository):
        self.repository = repository

    def add_favourite(self,user_id, game_id: int) -> Game:
        favourite_game = Game(
            game_id=game_id,
            user_id=user_id
        )
        self.repository.add(favourite_game)
        return favourite_game