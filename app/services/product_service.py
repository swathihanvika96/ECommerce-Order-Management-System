from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate


class ProductService:

    @staticmethod
    def create_product(db: Session, product: ProductCreate):

        existing_product = (
            db.query(Product)
            .filter(Product.name == product.name)
            .first()
        )

        if existing_product:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Product name already exists"
            )

        new_product = Product(
            name=product.name,
            description=product.description,
            price=product.price,
            stock=product.stock,
            category=product.category,
            is_active=True
        )

        db.add(new_product)
        db.commit()
        db.refresh(new_product)

        return new_product

    @staticmethod
    def get_all_products(
        db: Session,
        page: int = 1,
        limit: int = 10,
        category: str = None
    ):

        query = db.query(Product).filter(
            Product.is_active == True
        )

        if category:
            query = query.filter(
                Product.category == category
            )

        total_records = query.count()

        products = (
            query.offset((page - 1) * limit)
            .limit(limit)
            .all()
        )

        return {
            "total_records": total_records,
            "current_page": page,
            "limit": limit,
            "data": products
        }

    @staticmethod
    def get_product_by_id(
        db: Session,
        product_id: int
    ):

        product = (
            db.query(Product)
            .filter(
                Product.id == product_id,
                Product.is_active == True
            )
            .first()
        )

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        return product

    @staticmethod
    def update_product(
        db: Session,
        product_id: int,
        product_data: ProductUpdate
    ):

        product = (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        if (
            product_data.name
            and product_data.name != product.name
        ):

            existing = (
                db.query(Product)
                .filter(Product.name == product_data.name)
                .first()
            )

            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Product name already exists"
                )

        update_data = product_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(product, key, value)

        db.commit()
        db.refresh(product)

        return product

    @staticmethod
    def delete_product(
        db: Session,
        product_id: int
    ):

        product = (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        product.is_active = False

        db.commit()

        return {
            "message": "Product deleted successfully"
        }