from typing import Optional
from pydantic import BaseModel, Field
import re


class Employee(BaseModel):
    id: int = Field(..., title="Employee ID", description="Unique identifier for the employee.", gt=0)
    name: str = Field(
        ...,
        title="Employee Name",
        description="Full name of the employee.",
        min_length=3,
        max_length=50,
        example="Krishna Jangir"
    )
    department: Optional[str] = "General"
    salary: float = Field(
        ...,
        ge=10000,
        le=100000,
        description="Annual salary in USD"
    )


class User(BaseModel):
    email: str = Field(
        ...,
        regex=r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$',
        description="Email address of the user."
    )
    phone: str = Field(
        ...,
        regex=r'^\+?[1-9]\d{1,14}$',
        description="Phone number in E.164 format."
    )
    age: int = Field(
        ...,
        ge=0,
        le=150,
        description="Age of the user."
    )
    discount: float = Field(
        ...,
        ge=0,
        le=100,
        description="Discount percentage for the user."
    )
