from pydantic import BaseModel


class ProductOut(BaseModel):
    id: int
    title: str
    description: str
    brand: str
    category: str
    price: float
    image_url: str | None

    model_config = {"from_attributes": True}
