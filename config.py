import os
from dotenv import load_dotenv

load_dotenv()

# Ici nous n'avons fait qu'appeler nous variables d'environement afin de tout centraliser dans ce fichier
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE")
ACCESS_TOKEN_EXPIRE = os.getenv("ACCESS_TOKEN_EXPIRE")
SECRET_KEY = os.getenv("SECRET_KEY")
REFRESH_TOKEN_EXPIRE = os.getenv("REFRESH_TOKEN_EXPIRE")
SECRET_REFRESH_KEY = os.getenv("SECRET_REFRESH_KEY")
