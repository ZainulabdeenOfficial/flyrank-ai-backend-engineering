from pydantic import BaseModel, HttpUrl


class BookProduct(BaseModel):
    title: str
    price: float
    rating: int
    availability: bool
    upc: str
    description: str
    image_url: str
    category: str
    product_url: str
