from pydantic import BaseModel, ConfigDict, Field


class GameCreate(BaseModel):
    Name: str = Field(min_length=1, max_length=200)
    Genre: str = Field(min_length=1, max_length=200)
    Description: str = Field(min_length=1, max_length=200)
    Number_top: int = Field()
    Count_likes: int = Field()
    Outhour: str = Field(min_length=1, max_length=200)


class GameUpdate(BaseModel):
    Name: str = Field(min_length=1, max_length=200)
    Genre: str = Field(min_length=1, max_length=200)
    Description: str = Field(min_length=1, max_length=200)
    Number_top: int = Field()
    Count_likes: int = Field()
    Outhour: str = Field(min_length=1, max_length=200)

class GameResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    Name: str
    Genre: str
    Description: str
    Number_top: int
    Count_likes: int
    Outhour: str










































