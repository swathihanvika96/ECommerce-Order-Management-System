import uuid

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.payment import Payment
from app.schemas.payment import (
    PaymentCreate,
    PaymentStatus
)
from app.schemas.order import OrderStatus


class PaymentService:

    @staticmethod
    def create_payment(
        db: Session,
        order_id: int,
        payment_data: PaymentCreate
    ):

        # Check if order exists
        order = (
            db.query(Order)
            .filter(Order.id == order_id)
            .first()
        )

        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found"
            )

        # Prevent duplicate payment
        existing_payment = (
            db.query(Payment)
            .filter(Payment.order_id == order_id)
            .first()
        )

        if existing_payment:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Payment already exists for this order"
            )

        # Validate amount
        if payment_data.amount != order.total_amount:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Payment amount must match order amount"
            )

        # Generate transaction ID
        transaction_id = f"TXN-{uuid.uuid4().hex[:12].upper()}"

        payment = Payment(
            order_id=order.id,
            amount=payment_data.amount,
            payment_method=payment_data.payment_method.value,
            payment_status=PaymentStatus.SUCCESS.value,
            transaction_id=transaction_id
        )

        db.add(payment)

        # Update order status
        order.order_status = OrderStatus.CONFIRMED.value

        db.commit()
        db.refresh(payment)

        return payment

    @staticmethod
    def get_payment(
        db: Session,
        payment_id: int
    ):

        payment = (
            db.query(Payment)
            .filter(Payment.id == payment_id)
            .first()
        )

        if not payment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Payment not found"
            )

        return payment

    @staticmethod
    def get_payment_by_order(
        db: Session,
        order_id: int
    ):

        payment = (
            db.query(Payment)
            .filter(Payment.order_id == order_id)
            .first()
        )

        if not payment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Payment not found for this order"
            )

        return payment