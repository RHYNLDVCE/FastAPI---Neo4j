from pydantic import BaseModel
from typing import Optional

class MovieCreate(BaseModel):
    title: str
    genre: str
    director: str
    actor: str
    user_name: str
    rating: int

class MovieUpdate(BaseModel):
    new_title: Optional[str] = None
    new_actor: Optional[str] = None