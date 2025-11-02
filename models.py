from sqlalchemy import (
    Integer,
    String,
    Column,
    Enum,
    Date,
)
from database import Base


# On recree le modele de la table Clients cree en mysql
class Clients(Base):
    # Vous devez exactement entrer le meme nom que votre table sur mysql sinon sqlalchemy ne trouveras pas votre table
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, nullable=False, autoincrement=True)
    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    date_naiss = Column(Date, nullable=False)
    tel = Column(String(9), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    password = Column(String(255), nullable=False)

    def dict(self):
        return {
            "id": self.id,
            "nom": self.nom,
            "prenom": self.prenom,
            "date_naiss": self.date_naiss,
            "tel": self.tel,
            "email": self.email,
        }
