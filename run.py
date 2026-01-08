import os
from dotenv import load_dotenv
from sqlalchemy import true
from app import create_app, api
from app.service.product import Product

load_dotenv()

config = os.getenv('APP_SETTINGS')
app = create_app(config)


# Endpoint products
api.add_resource(Product, '/products')


api.init_app(app)


if __name__ == '__main__':
    app.run(host=os.getenv('API_HOST'), port=os.getenv('API_PORT'), debug=true)