from datetime import datetime
from pydantic import BaseModel


# def get_full_name(first_name: str, last_name: str):
#     full_name = first_name.title() + " " + last_name.title() + "!!"
#     return full_name


# print(get_full_name("Krishna", "Jangir"))


# def get_name_with_age(name: str, age: int):
#     name_with_age = name + " is this old: " + str(age)
#     return name_with_age


# def process_items(items: list[str]):
#     for item in items:
#         print(item)


# def print_name(name: str | None=None):
#     if name is not None:
#         print(f"Hello, {name}!!")
#     else:
#         print("Hello Guest!!")


# class Person:
#     def __init__(self, name: str):
#         self.name = name


# def get_person_name(person: Person):
#     return person.name


class User(BaseModel):
    id: int
    name: str = "Krishna Jangir"
    signup_ts: datetime | None = None
    friends: list[int] = []


external_data = {
    "id": "123",
    "signup_ts": "2026-09-23 10:45",
    "friends": [1, "2", b"3"]
}


user = User(**external_data)
print(user)
