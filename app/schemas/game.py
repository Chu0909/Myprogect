from pydantic import BaseModel

class GameCreate(BaseModel):
    Name: str
    Outhour: str
    Genre: str

class BookResponse(BaseModel):
    id: int
    Name: str
    Outhour: str
    Genre: str


from pydantic import BaseModel, ConfigDict, Field


class GameCreate(BaseModel):
    Name: str = Field(min_length=1, max_length=200)
    Outhour: str = Field(min_length=1, max_length=200)


class GameUpdate(BaseModel):
    Name: str | None = Field(default=None, min_length=1, max_length=200)
    Outhour: str | None = Field(default=None, min_length=1, max_length=200)


class GameResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    Name: str
    Outhour: str











































