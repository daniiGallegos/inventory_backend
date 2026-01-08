from flask_restful import Resource
from app.api.products import get_products

class Product(Resource):
    print("llega a la clase")
    def get (self):
        try:
            response = get_products()
        except Exception as e:
            print("ERROR PETICION")