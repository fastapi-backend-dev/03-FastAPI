from pydantic import BaseModel, field_validator, model_validator


class User(BaseModel):
    username: str

    @field_validator("username")
    @classmethod
    def validate_username_length(cls, value):
        if len(value) < 4:
            raise ValueError("Length of username must be greater than or equal to 4")
        return value


class SignupData(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode="after")
    @classmethod
    def check_password(cls, values):
        if values.password != values.confirm_password:
            raise ValueError("Passwod and confirm password do not match")
        return values
