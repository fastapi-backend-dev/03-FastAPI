from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    is_active: bool


input_data: dict = {
    "id": 101,
    "name": "Krishna",
    "is_active": True
}

user1 = User(**input_data)
print(user1)
