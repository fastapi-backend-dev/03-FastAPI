from pydantic import BaseModel
from typing import Optional


class Cart(BaseModel):
    id: int
    items: list[str]
    quantities: dict[str, int]


class BlogPost(BaseModel):
    title: set
    content: str
    image_url: Optional[str] = None
