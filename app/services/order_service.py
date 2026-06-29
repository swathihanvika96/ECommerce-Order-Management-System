from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.cart import Cart
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.product import Product
from app.schemas.order import OrderStatus


class OrderService:

    @staticmethod
    def create_order(db: Session, customer_id: int):

        cart_items = (
            db.query(Cart)
            .filter(Cart.customer_id == customer_id)
            .all()
        )

        if not cart_items:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cart is empty"
            )

        total_amount = 0

        # Validate stock before creating order
        for item in cart_items:

            product = (
                db.query(Product)
                .filter(Product.id == item.product_id)
                .first()
            )

            if not product:
                raise HTTPException(
                    status_code=404,
                    detail=f"Product {item.product_id} not found"
                )

            if not product.is_active:
                raise HTTPException(
                    status_code=400,
                    detail=f"{product.name} is inactive"
                )

            if product.stock < item.quantity:
                raise HTTPException(
                    status_code=400,
                    detail=f"Insufficient stock for {product.name}"
                )

            total_amount += product.price * item.quantity

        order = Order(
            customer_id=customer_id,
            total_amount=total_amount,
            order_status=OrderStatus.PENDING.value
        )

        db.add(order)
        db.commit()
        db.refresh(order)

        # Create order items and reduce stock
        for item in cart_items:

            product = (
                db.query(Product)
                .filter(Product.id == item.product_id)
                .first()
            )

            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=item.quantity,
                price=product.price
            )

            db.add(order_item)

            product.stock -= item.quantity

            db.delete(item)

        db.commit()

        return {
            "message": "Order placed successfully",
            "order_id": order.id,
            "total_amount": order.total_amount,
            "order_status": order.order_status
        }

    @staticmethod
    def get_orders(
        db: Session,
        customer_id: int,
        page: int = 1,
        limit: int = 10,
        status_filter: str = None
    ):

        query = (
            db.query(Order)
            .filter(Order.customer_id == customer_id)
        )

        if status_filter:
            query = query.filter(
                Order.order_status == status_filter
            )

        total_records = query.count()

        orders = (
            query.offset((page - 1) * limit)
            .limit(limit)
            .all()
        )

        return {
            "total_records": total_records,
            "current_page": page,
            "limit": limit,
            "data": orders
        }

    @staticmethod
    def get_order_by_id(
        db: Session,
        order_id: int,
        customer_id: int
    ):

        order = (
            db.query(Order)
            .filter(
                Order.id == order_id,
                Order.customer_id == customer_id
            )
            .first()
        )

        if not order:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

        items = (
            db.query(OrderItem)
            .filter(OrderItem.order_id == order.id)
            .all()
        )

        order_items = []

        for item in items:

            product = (
                db.query(Product)
                .filter(Product.id == item.product_id)
                .first()
            )

            order_items.append({
                "product_id": product.id,
                "product_name": product.name,
                "quantity": item.quantity,
                "price": item.price,
                "subtotal": item.quantity * item.price
            })

        return {
            "id": order.id,
            "customer_id": order.customer_id,
            "total_amount": order.total_amount,
            "order_status": order.order_status,
            "items": order_items
        }

    @staticmethod
    def update_order_status(
        db: Session,
        order_id: int,
        status_value: str
    ):

        order = (
            db.query(Order)
            .filter(Order.id == order_id)
            .first()
        )

        if not order:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

        order.order_status = status_value

        db.commit()
        db.refresh(order)

        return order