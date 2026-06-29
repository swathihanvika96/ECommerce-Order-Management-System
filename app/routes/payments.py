from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.payment import (
    PaymentCreate,
    PaymentResponse
)
from app.services.payment_service import PaymentService
from app.utils.roles import get_current_customer

router = APIRouter(
    prefix="/api/v1/payments",
    tags=["Payments"]
)


@router.post(
    "/{order_id}",
    response_model=PaymentResponse,
    status_code=201
)
def create_payment(
    order_id: int,
    payment: PaymentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_customer)
):
    """
    Customer makes payment for an order.
    """
    return PaymentService.create_payment(
        db=db,
        order_id=order_id,
        payment_data=payment
    )


@router.get(
    "/{payment_id}",
    response_model=PaymentResponse
)
def get_payment(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_customer)
):
    """
    Get payment details by Payment ID.
    """
    return PaymentService.get_payment(
        db=db,
        payment_id=payment_id
    )


@router.get(
    "/order/{order_id}",
    response_model=PaymentResponse
)
def get_payment_by_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_customer)
):
    """
    Get payment details by Order ID.
    """
    return PaymentService.get_payment_by_order(
        db=db,
        order_id=order_id
    )