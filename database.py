import config
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import create_engine
from sqlalchemy.ext.declarative import declarative_base


try:
    # A ce niveau, c'est avec cette url que vous pourez vous connecter à votre base de donnees mysql
    DATABASE_URL = f"mysql+pymysql://{config.MYSQL_USER}:{config.MYSQL_PASSWORD}@localhost:3306/{config.MYSQL_DATABASE}"

    engine = create_engine(DATABASE_URL)

    SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)
except Exception as e:
    print(f"Echec de la connexion a la base de donnee: {e}")

"""Cette fonction permet d'ouvrir une session de connexion a votre base de données,c'est donc cette fonction 
    qu'on fera appel chaque fois qu'on voudra faire des manipulations au niveau de la base de données""" 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


Base = declarative_base()
