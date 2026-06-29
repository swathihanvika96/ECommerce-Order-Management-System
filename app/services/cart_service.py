from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.cart import Cart
from app.models.product import Product
from app.schemas.cart import CartCreate


class CartService:

    @staticmethod
    def add_to_cart(
        db: Session,
        customer_id: int,
        cart_data: CartCreate
    ):

        product = (
            db.query(Product)
            .filter(
                Product.id == cart_data.product_id,
                Product.is_active == True
            )
            .first()
        )

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found or inactive"
            )

        if cart_data.quantity > product.stock:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Requested quantity exceeds stock"
            )

        existing_cart = (
            db.query(Cart)
            .filter(
                Cart.customer_id == customer_id,
                Cart.product_id == cart_data.product_id
            )
            .first()
        )

        if existing_cart:

            new_quantity = existing_cart.quantity + cart_data.quantity

            if new_quantity > product.stock:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Requested quantity exceeds stock"
                )

            existing_cart.quantity = new_quantity

            db.commit()
            db.refresh(existing_cart)

            return {
                "message": "Cart updated successfully"
            }

        cart = Cart(
            customer_id=customer_id,
            product_id=cart_data.product_id,
            quantity=cart_data.quantity
        )

        db.add(cart)
        db.commit()
        db.refresh(cart)

        return {
            "message": "Product added to cart successfully"
        }

    @staticmethod
    def get_cart(
        db: Session,
        customer_id: int
    ):

        cart_items = (
            db.query(Cart)
            .filter(Cart.customer_id == customer_id)
            .all()
        )

        result = []

        total_amount = 0

        for item in cart_items:

            product = (
                db.query(Product)
                .filter(Product.id == item.product_id)
                .first()
            )

            subtotal = product.price * item.quantity

            total_amount += subtotal

            result.append(
                {
                    "cart_id": item.id,
                    "product_id": product.id,
                    "product_name": product.name,
                    "price": product.price,
                    "quantity": item.quantity,
                    "subtotal": subtotal
                }
            )

        return {
            "total_items": len(result),
            "total_amount": total_amount,
            "items": result
        }

    @staticmethod
    def remove_from_cart(
        db: Session,
        customer_id: int,
        product_id: int
    ):

        cart_item = (
            db.query(Cart)
            .filter(
                Cart.customer_id == customer_id,
                Cart.product_id == product_id
            )
            .first()
        )

        if not cart_item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found in cart"
            )

        db.delete(cart_item)
        db.commit()

        return {
            "message": "Product removed from cart successfully"
        }