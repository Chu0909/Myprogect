from app.database import Base, SessionLocal, engine
from app.models.game import Game
from app.repositories.game_repository import GameRepository

Base.metadata.create_all(bind=engine)

db = SessionLocal()

repository = GameRepository(db)

game = Game(
    Name="Мстители",
    Outhour="Марвел",
)

repository.create(game)

games = repository.get_all()

for book in games:
    print(game.id, game.Name, book.Outhour)

db.close()