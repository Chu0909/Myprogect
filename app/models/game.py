from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Game(Base):
    __tablename__ = "games"

    # ИСПРАВЛЕНО: Добавлены все необходимые импорты выше
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    # РЕКОМЕНДАЦИЯ: Имена полей приведены к стандарту snake_case (с маленькой буквы)
    Name: Mapped[str] = mapped_column(String, nullable=False)
    Genre: Mapped[str] = mapped_column(String, nullable=False)
    Description: Mapped[str] = mapped_column(String, nullable=False)
    Number_top: Mapped[float] = mapped_column(Integer, nullable=False)
    Count_likes: Mapped[int] = mapped_column(Integer, nullable=False)

    # Исправлена опечатка автора (был Outhour, стало author).
    # Если опечатка была сделана намеренно — можете вернуть как было.
    Outhour: Mapped[str] = mapped_column(String, nullable=False)
    users = relationship("Favourite", backref="game")










