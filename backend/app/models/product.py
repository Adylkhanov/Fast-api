from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Text
from ..database import Base
from sqlalchemy.orm import relationship
from datetime import datetime

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index= True)
    description = Column(Text, nullable=True)
    price = Column(Float, nullable=False)
    categpory_id = Column(Integer, ForeignKey("categories.id"), nullable=False )
    image_url = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price={self.price})>"


