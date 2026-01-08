from dataclasses import field
from sqlalchemy import true
from app import db, ma

class product(db.Model):
    id = db.Column(db.Integer, primary_key=true)
    name= db.Column(db.String(100))
    
    def __repr__(self):
        return '<Products >' % self.id
    
class ProductSchema(ma.SQLAlchemySchema):
    class Meta:
        fields = (
            'id',
            'name'
        )

product_schema = ProductSchema()
products_schema = ProductSchema(many=True)