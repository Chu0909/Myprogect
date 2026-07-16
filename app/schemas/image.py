from pydantic import BaseModel


class ImageUploadResponse(BaseModel):
    photo_path: str
