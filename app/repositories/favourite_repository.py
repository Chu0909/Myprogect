from sqlalchemy.orm import Session

from app.models.favourite import Favourite

class FavoriteRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, favourites: Favourite ) -> Favourite :
        self.db.add(favourites)
        self.db.commit()
        self.db.refresh(favourites)

        return favourites

    def update(self,favourites: Favourite ) -> Favourite:
        self.db.add(favourites)
        self.db.commit()
        self.db.refresh(favourites)

        return favourites

    def get_all(self) -> list[type[Favourite]]:
        return self.db.query(Favourite).all()

    def get_by_id(
            self,
            game_id: int,
    ) -> type[Favourite] | None:

        return (
            self.db.query()
            .filter(Favourite.id == game_id)
            .first()
        )

    def delete(self, favourites: Favourite ) -> None:
        self.db.delete(favourites)
        self.db.commit()


