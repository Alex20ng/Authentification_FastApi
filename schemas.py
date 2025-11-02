import re
from datetime import date
from pydantic import BaseModel, ConfigDict, EmailStr, field_validator

"""Dans ce fichier, nous avons créé des schemas de validation des donnéees c'est pour controler
    les données que l'utilisateur va envoyer et celles qu'il va recevoir
"""


# Ici dans LoginIn l'utilisateur va envoyer son email et son password
class LoginIn(BaseModel):
    email: str
    password: str


# Et ici dans loginOut nous allons le renvoyer son token(jeton de connexion)
class LoginOut(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str

    model_config = ConfigDict(from_attributes=True)


class ClientIn(BaseModel):
    nom: str
    prenom: str
    date_naiss: date
    tel: str
    email: EmailStr
    password: str

    """Cette fonction permet d'imposer que le numero de telephone commence par 06 ou 04 et doit au total contenir
        9 chiffres. Cela est fait avec la lib regex mais dans ce tutoriel nous n'aborderons pas ce sujet, d'ailleurs
        ce bloc de code est optionel, vous pouvez le mettre ou non"""

    @field_validator("tel")
    def validate_tel(cls, value):
        pattern = r"^(04|06)[0-9]{7}$"
        if not re.match(pattern, value):
            raise ValueError(
                "Numéro de téléphone invalide. Format attendu : 04xxxxxxxx ou 06xxxxxxxx"
            )
        return value


class ClientOut(BaseModel):
    id: int
    nom: str
    prenom: str
    date_naiss: date
    tel: str
    email: EmailStr

    @field_validator("tel")
    def validate_tel(cls, value):
        pattern = r"^(04|06)[0-9]{7}$"
        if not re.match(pattern, value):
            raise ValueError(
                "Numéro de téléphone invalide. Format attendu : 04xxxxxxxx ou 06xxxxxxxx"
            )
        return value

    model_config = ConfigDict(from_attributes=True)
