from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from flask_api import FlaskAPI
from flask_restful import Api
from app.config.config import app_config
from flasgger import Swagger

db = SQLAlchemy()
ma = Marshmallow()
api = Api()

def create_app(config):
    app = FlaskAPI(__name__)
    
    Swagger(app)
    
    app.config.from_object(app_config[config])
    # app.config.from_pyfile('config.py')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False
    
    db.init_app(app)
    ma.init_app(app)

    
    return app