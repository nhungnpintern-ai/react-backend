from pydantic import BaseModel, Field


class Product(BaseModel):
    name: str
    price: int = Field(gt=1)


class ProductResponse(BaseModel):
    id: int
    name: str
    price: int

    class Config:
        orm_mode = True
