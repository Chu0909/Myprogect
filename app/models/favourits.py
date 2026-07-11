from sqlalchemy import Integer, String, Column, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class Favorites(Base):
    __tablename__ = "favourites"

    id = Column(Integer, primary_key=True)
    games_id = Column(Integer, ForeignKey("games.id"))
    my_like = Column(Integer, ForeignKey("users.id"))


