from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.models.product import Product


class RecommendationService:
    @staticmethod
    def fetch_relevant_products(db: Session, query: str, limit: int = 5) -> list[Product]:
        terms = [term.strip() for term in query.split() if term.strip()]
        if not terms:
            stmt = select(Product).limit(limit)
            return list(db.scalars(stmt))

        filters = [
            or_(
                Product.title.ilike(f"%{term}%"),
                Product.description.ilike(f"%{term}%"),
                Product.category.ilike(f"%{term}%"),
                Product.brand.ilike(f"%{term}%"),
            )
            for term in terms[:4]
        ]

        stmt = select(Product)
        for condition in filters:
            stmt = stmt.where(condition)
        stmt = stmt.limit(limit)

        return list(db.scalars(stmt))
