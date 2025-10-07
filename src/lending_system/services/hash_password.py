from passlib.hash import argon2

class PassHash:

    @staticmethod
    def hash(password: str) -> str:
        hashed_pass = argon2.hash(password)
        return hashed_pass
    
    @staticmethod
    def verify(password: str, hashed_pass: str) -> bool:
        return argon2.verify(password, hashed_pass)