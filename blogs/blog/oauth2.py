from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends
from . import schemas
from jose import jwt,JWTError
from .import token


oauth2_scheme=OAuth2PasswordBearer(tokenUrl="login")


async def get_current_user(tokens:schemas.Token=Depends(oauth2_scheme)):
    return token.verify_user(tokens)