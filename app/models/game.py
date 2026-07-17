from typing import List
from sqlalchemy import String, Integer, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    # Поля с большой буквы (для обратной совместимости с вашим фронтендом)
    Name: Mapped[str] = mapped_column(String, nullable=False)
    Genre: Mapped[str] = mapped_column(String, nullable=False)
    Description: Mapped[str] = mapped_column(String, nullable=False)
    Number_top: Mapped[float] = mapped_column(Float,
                                              nullable=False)  # Исправлено: Float вместо Integer для оценки вроде 4.5
    Count_likes: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    Outhour: Mapped[str] = mapped_column(String, nullable=False)

    # Отношения (Исправлен импорт и типизация)
    users = relationship("Favourite", backref="game", cascade="all, delete-orphan")

    # ИСПРАВЛЕНО: Сделано nullable=True (могут быть пустыми при создании игры)
    photo_path: Mapped[str] = mapped_column(String, nullable=True)

    












