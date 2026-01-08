import os
from dotenv import load_dotenv

load_dotenv()

class Config(object):
    DEBUG = False
    CSRF_ENABLED = True
    SECRET = os.getenv('SECRET')
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}".format(
        DB_USER=os.getenv("DB_USER"),
        DB_PASS=os.getenv("DB_PASS"),
        DB_HOST=os.getenv("DB_HOST"),
        DB_NAME=os.getenv("DB_NAME")
    )

class LocalConfig(Config):
    DEBUG = True
    CSRF_ENABLED = True
    SECRET = os.getenv('SECRET')
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}".format(
        DB_USER=os.getenv("DB_USER"),
        DB_PASS=os.getenv("DB_PASS"),
        DB_HOST=os.getenv("DB_HOST"),
        DB_NAME=os.getenv("DB_NAME")
    )

app_config = {
    'local': LocalConfig
}