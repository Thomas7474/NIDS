import os
from urllib.parse import quote_plus
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")

    user = os.getenv("DB_USER")
    password = quote_plus(os.getenv("DB_PASSWORD"))
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    database = os.getenv("DB_NAME")

    SQLALCHEMY_DATABASE_URI = (
    "mysql+pymysql://root:root@123@localhost/nids_db"
)

SQLALCHEMY_TRACK_MODIFICATIONS = False