from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.product import Product
from app.schemas.product import ProductOut

router = APIRouter(prefix="/products", tags=["products"])


@router.get("", response_model=list[ProductOut])
def list_products(
    q: str | None = Query(default=None),
    category: str | None = Query(default=None),
    limit: int = Query(default=20, le=100),
    db: Session = Depends(get_db),
) -> list[ProductOut]:
    stmt = select(Product)
    if q:
        stmt = stmt.where(Product.title.ilike(f"%{q}%"))
    if category:
        stmt = stmt.where(Product.category.ilike(f"%{category}%"))
    stmt = stmt.limit(limit)
    return list(db.scalars(stmt))
