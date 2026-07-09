from sqlite3 import Blob

from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    Name: Mapped[str] = mapped_column(String, nullable=False)

    Genre: Mapped[str] = mapped_column(String, nullable=False)

    Description:Mapped[str] = mapped_column(String, nullable=False)

    Number_top: Mapped[int] = mapped_column(Integer, nullable=False)

    Count_likes: Mapped[int] = mapped_column(Integer, nullable=False)

    Outhour: Mapped[str] = mapped_column(String, nullable=False)











