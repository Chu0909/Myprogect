from pydantic import BaseModel, ConfigDict, Field


class GameCreate(BaseModel):
    Name: str = Field( max_length=200)
    Genre: str = Field( max_length=200)
    Description: str = Field( max_length=1000)
    Number_top: float = Field()
    Count_likes: int = Field()
    Outhour: str = Field(max_length=200)


class GameUpdate(BaseModel):
    Name: str = Field( max_length=200)
    Genre: str = Field( max_length=200)
    Description: str = Field( max_length=1000)
    Number_top: float = Field()
    Count_likes: int = Field()
    Outhour: str = Field(max_length=200)


class GameResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    Name: str
    Description: str
    photo_path: str | None











































