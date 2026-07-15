from sqlalchemy import Integer, Column, ForeignKey, UniqueConstraint
from app.database import Base


class Favourite(Base):
    __tablename__ = "favourite"
    __table_args__ = (
        UniqueConstraint("user_id", "game_id"),
    )

    id = Column(Integer, primary_key=True)
    game_id = Column(Integer, ForeignKey("games.id"))
    user_id = Column(Integer, ForeignKey("users.id"))


