from sqlalchemy.orm import Session

from app.models.favourits import Favorites

class FavoritesRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, favourites: Favorites ) -> Favorites :
        self.db.add(favourites)
        self.db.commit()
        self.db.refresh(favourites)

        return favourites

    def update(self,favourites: Favorites ) -> Favorites:
        self.db.add(favourites)
        self.db.commit()
        self.db.refresh(favourites)

        return favourites

    def get_all(self) -> list[type[Favorites]]:
        return self.db.query(Favorites).all()

    def get_by_id(
            self,
            game_id: int,
    ) -> type[Favorites] | None:

        return (
            self.db.query()
            .filter(Favorites.id == game_id)
            .first()
        )

    def delete(self, favourits: Favorites ) -> None:
        self.db.delete(favourits)
        self.db.commit()


