from pydantic import BaseModel, Field

from app.schemas.product import ProductOut


class ChatRequest(BaseModel):
    session_id: str = Field(min_length=3, max_length=120)
    message: str = Field(min_length=1, max_length=3000)


class ChatResponse(BaseModel):
    answer: str
    products: list[ProductOut] = []
