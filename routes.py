import uuid
import logging
from sqlalchemy.orm import Session
import models, database, schemas, auth
from fastapi import Depends, HTTPException, status, APIRouter


route = APIRouter()


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


@route.post("/connexion", response_model=schemas.LoginOut)
async def connexion(data: schemas.LoginIn, db: Session = Depends(database.get_db)):

    client = db.query(models.Clients).filter(models.Clients.email == data.email).first()
    if not client and not auth.verify_password(data.password, client.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect",
        )

    access_token = auth.create_access_token(
        {
            "sub": client.email,
            "jti": str(uuid.uuid4()),
        }
    )
    refresh_token = await auth.create_refresh_token(
        {
            "sub": client.email,
            "jti": str(uuid.uuid4()),
        }
    )

    logging.info(f"{client.email} vient de se connecter")

    return schemas.LoginOut(
        access_token=access_token, refresh_token=refresh_token, token_type="bearer"
    )


@route.post("/creation_compte", response_model=schemas.ClientOut, status_code=201)
def create_compte(data: schemas.ClientIn, db: Session = Depends(database.get_db)):
    user = db.query(models.Clients).filter(models.Clients.email == data.email).first()
    try:
        if user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Le client existe deja dans la base de donnees",
            )
        client_data = data.model_dump()
        hashed_password = auth.password_hash(client_data.pop("password"))
        db_client = models.Clients(**client_data, password=hashed_password)

        db.add(db_client)
        db.commit()
        db.refresh(db_client)

        logging.info(f"{data.email} vient de creer un compte")

        return db_client
    except Exception as e:
        db.rollback()
        logging.error(f"Echec de la creation de compte: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Erreur lors de la creation de compte: {str(e)}",
        )
