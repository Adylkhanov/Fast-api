from pydantic import BaseModel, Field


class CategoryBase(BaseModel):
    name : str  = Field(..., min_length=4, max_length=100, 
                        description="Name of the category")
    slug : str  = Field(..., min_length=4, max_length=100,
                        description="URL-friendly identifier for the category")
    


class CategoryCreate(CategoryBase):
    pass

class CategoryResponse(CategoryBase):
    id : int = Field(..., description="Unique identifier of the category")

    class Config:
        form_attributes = True
