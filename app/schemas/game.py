from pydantic import BaseModel, ConfigDict, Field


class GameCreate(BaseModel):
    Name: str = Field(min_length=1, max_length=200)
    Description: str = Field(min_length=1, max_length=200)
    Count_likes: int = Field()


class GameUpdate(BaseModel):
    Name: str = Field(min_length=1, max_length=200)
    Description: str = Field(min_length=1, max_length=200)
    Count_likes: int = Field()

class GameResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    Name: str
    Description: str
    Count_likes: int










































