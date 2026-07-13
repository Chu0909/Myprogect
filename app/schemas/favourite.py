from pydantic import BaseModel, ConfigDict, Field

class FavouriteCreate(BaseModel):
    games_id:int = Field()
    user_id:int = Field()


class FavouriteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    games_id: int
    user_id: int