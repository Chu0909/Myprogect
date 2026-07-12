from pydantic import BaseModel, ConfigDict, Field

class FavouritesCreate(BaseModel):
    games_id:int = Field()
    user_id:int = Field()


class FavouritesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    games_id: int
    user_id: int