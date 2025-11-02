import config
from jose import jwt
from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext
from fastapi.security.oauth2 import OAuth2PasswordBearer

# Selection du schemes afin de pouvoir progéter nos routes mais dans ce tutoriel nous n'allons pas aborder cette notion
oauth2_schemes = OAuth2PasswordBearer(tokenUrl="login")

# Selection de l'algorithme de hashage
psw_context = CryptContext(schemes=["argon2"], deprecated="auto")


# Fonction pour hasher le mot de passe
def password_hash(password: str) -> str:
    return psw_context.hash(password)


# Fonction pour verifier si le mot de passe réel correspond au mot de passe hashé
def verify_password(password: str, password_hashed: str) -> bool:
    return psw_context.verify(password, password_hashed)


# Fonction pour creer un access_token afin de gerer les connexions utilisateurs
def create_access_token(data: dict) -> str:
    if "sub" not in data:
        raise ValueError("le payload doit contenir le champ sub")

    to_encode = data.copy()
    exp = datetime.now(timezone.utc) + timedelta(
        minutes=int(config.ACCESS_TOKEN_EXPIRE)
    )
    to_encode.update({"exp": exp})

    token = jwt.encode(to_encode, config.SECRET_KEY, algorithm="HS256")
    return token


"""Fonction pour creer un refresh token  à fin de rendre la session utilisateur plus  longue pour permet 
    le mecanisme de refresh token mais dans ce petit tutoriel nous n'allons pas aborder ce point"""


async def create_refresh_token(data: dict) -> str:
    if "sub" not in data or "jti" not in data:
        raise ValueError("le token est invalide")

    to_encode = data.copy()
    exp = datetime.now(timezone.utc) + timedelta(days=int(config.REFRESH_TOKEN_EXPIRE))
    to_encode.update({"exp": exp})

    token = jwt.encode(to_encode, config.SECRET_REFRESH_KEY, algorithm="HS256")
    return token
