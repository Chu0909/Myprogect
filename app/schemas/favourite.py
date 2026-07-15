from pydantic import BaseModel, ConfigDict, Field

class FavouriteCreate(BaseModel):
    game_id: int
    user_id: int


class FavouriteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    game_id: int
    user_id: int