from fastapi import APIRouter, status, Depends, HTTPException
from pydantic import BaseModel
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from typing import Annotated
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone

from models import Users
from database import SessionLocal

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

SECREY_KEY = "dbd707c1f0fe5c5dd502d5804a8d69902b6beaf4ed3f0f92989ecaa95d3b498b"
ALGORITH = "HS256"

bycrpt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2PasswordBearer is a class provided by FastAPI that implements the OAuth2 password flow.
# It is used to extract the access token from the Authorization header of incoming requests.
# The tokenUrl parameter specifies the URL where clients can obtain an access token by providing their username and password.
# In this case, the tokenUrl is set to "auth/token", which means that clients can obtain an access token by sending a POST request to the
# "/auth/token" endpoint with their username and password.
# The extracted access token can then be used to authenticate subsequent requests to protected endpoints.
# For example, if a client wants to access a protected endpoint that requires authentication, they can include the access token in the
# Authorization header of their HTTP request, and the server will verify the token to ensure that the client is authorized to access
# the requested resource.
oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")


class CreateUserRequest(BaseModel):
    username: str
    email: str
    first_name: str
    last_name: str
    password: str
    role: str


# token_type here is used to specify the type of token being returned, which is typically "bearer" for OAuth2 authentication.
# The access_token is the actual token that the client will use to authenticate subsequent requests to protected endpoints.
# bearer token is a type of access token that is used in OAuth2 authentication.
# It is called "bearer" because the client must include the token in the Authorization header of their HTTP requests,
# and the server will "bear" or accept the token as proof of authentication.
class Token(BaseModel):
    access_token: str
    token_type: str


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]


def authenticate_user(username: str, password: str, db: db_dependency):
    user = db.query(Users).filter(Users.username == username).first()
    if not user:
        return False

    if not bycrpt_context.verify(password, user.hashed_password):
        return False

    return user


def create_access_token(username: str, user_id: int, expires_delta: timedelta):
    # encode the data to create a JWT token with the username, user ID, and expiration time
    # sub is a standard claim in JWT that represents the subject of the token, which in this case is the username of the authenticated user.
    # id is a custom claim that represents the unique identifier of the authenticated user.
    encode = {"sub": username, "id": user_id}

    # timezone.utc is used to ensure that the expiration time is calculated in UTC,
    # which is a standard practice for handling time in distributed systems.
    expires = datetime.now(timezone.utc) + expires_delta

    # exp is a standard claim in JWT that represents the expiration time of the token, which is calculated by adding the
    # expires_delta to the current UTC time.
    encode.update({"exp": expires})

    # jwt is a library that provides functions for encoding and decoding JSON Web Tokens (JWTs).
    # jwt.encode is used to create a JWT token by encoding the data in the encode dictionary
    # using the SECREY_KEY and ALGORITH specified earlier.
    # The resulting token can be used by the client to authenticate subsequent requests to protected endpoints.
    # The SECREY_KEY is a secret key that is used to sign the token and verify its authenticity.
    # The ALGORITH specifies the algorithm used to sign the token, which in this case is HS256 (HMAC with SHA-256).
    # The resulting token is a string that can be included in the Authorization header of HTTP requests to authenticate the user.
    # Token consists of three parts separated by dots: header, payload, and signature.
    # The header contains metadata about the token, such as the algorithm used for signing.
    # The payload contains the claims, which are statements about an entity (typically, the user) and additional data.
    # The signature is used to verify that the sender of the JWT is who it says it is and to ensure that the message wasn't changed
    # along the way.
    return jwt.encode(encode, SECREY_KEY, algorithm=ALGORITH)


async def get_current_user(token: Annotated[str, Depends(oauth2_bearer)]):
    try:
        payload = jwt.decode(token, SECREY_KEY, algorithms=[ALGORITH])
        username: str = payload.get("sub")
        user_id: str = payload.get("id")

        if username is None or user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate user")

        return {"username": username, "id": user_id}
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate user")


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(db: db_dependency, create_user_request: CreateUserRequest):
    create_user_model = Users(
        username=create_user_request.username,
        email=create_user_request.email,
        first_name=create_user_request.first_name,
        last_name=create_user_request.last_name,
        hashed_password=bycrpt_context.hash(create_user_request.password),
        role=create_user_request.role
    )

    db.add(create_user_model)
    db.commit()


@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: db_dependency):
    user = authenticate_user(form_data.username, form_data.password, db)

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate user")

    token = create_access_token(user.username, user.id, timedelta(minutes=30))
    
    return {"access_token": token, "token_type": "bearer"}
