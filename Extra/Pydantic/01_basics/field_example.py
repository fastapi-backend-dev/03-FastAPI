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


cart_data = {
    "id": 123,
    "items": ["Laptop", "Mouse", "Keyboard"],
    "quantities": {"Laptop": 1, "Mouse": 2, "Keyboard": 1}
}

cart = Cart(**cart_data)
print(cart)
