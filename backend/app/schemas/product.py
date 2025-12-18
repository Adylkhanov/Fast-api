from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from .category import CategoryResponse

class ProductBase(BaseModel):

    name : str = Field(..., min_length = 2, max_length=200,
                       description="Name of the product")
    description : Optional[str] = Field(None, max_length=1000,
                                       description="Description of the product")
    price : float = Field(..., gt=0,
                         description="Price of the product") 
    category_id : int = Field(..., 
                              description="ID of the category the product belongs to")
    image_url : Optional[str] = Field(None, 
                                      description="URL of the product image")
    

class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id : int = Field(..., description="Unique identifier of the product")
    name : str 
    description : Optional[str]
    category_id: int
    image_url : Optional[str]
    created_at : datetime
    price : float 
    category : CategoryResponse = Field(..., description = "Product category detaiils")

    class Config:
        form_attributes = True



class ProductsListResponse(BaseModel):
    products : list[ProductResponse] 
    total : int = Field(..., description="Total number of products")
    


    