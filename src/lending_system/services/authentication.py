from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException
from jose import jwt, JWTError
from typing import Annotated
from src.lending_system.db.config import settings
from time import time
from pydantic import BaseModel, Field

class Token(BaseModel):
    access_token : str
    token_header : str = Field(default='bearer')

oauth_scheme = OAuth2PasswordBearer(tokenUrl='/login')

class Authentication:

    @staticmethod
    def generate_token(user_id:int, role: str):
        encoding_claims = {
            "iss" : "FastAPI-issuer",
            "sub" : str(user_id),
            "role" : role,
            "aud" : "FastAPI-clients",
            "exp" : time() + (15 * 60)
        }
        #Encountered error because old key and algo was stored in pycache.
        _jwt = jwt.encode(encoding_claims, key=settings.SECRET_KEY, algorithm=settings.ALGORITHM)
        return Token(access_token=_jwt)
    
    @staticmethod
    def validate_token(token: Annotated[str, Depends(oauth_scheme)]):
        try:
            payload = jwt.decode(token, key=settings.SECRET_KEY, algorithms=[settings.ALGORITHM],
                                 audience="FastAPI-clients", issuer="FastAPI-issuer")
        except JWTError:
            raise HTTPException(status_code=403, detail="Forbidden. Invalid Token!")
        
        if payload.get('exp') < time():
            raise HTTPException(status_code=403, detail="Forbidden. Token Expired!")
        
        return payload
    
    @staticmethod
    def authorization(accessors: list):
        def valid_access(token_claims: Annotated[dict, Depends(Authentication.validate_token)]):
            accessor_role = token_claims.get('role')
            if accessor_role in accessors:
                accessor_id = token_claims.get('sub')
                return int(accessor_id)
            
            raise HTTPException(status_code=403, detail="Forbidden access")
        
        return valid_access
