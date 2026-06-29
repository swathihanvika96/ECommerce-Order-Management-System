from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.order import (
    OrderResponse,
    OrderStatusUpdate,
)
from app.services.order_service import OrderService
from app.utils.roles import (
    get_current_customer,
    get_current_admin,
)

router = APIRouter(
    prefix="/api/v1/orders",
    tags=["Orders"]
)


# -----------------------------
# Customer - Place Order
# -----------------------------
@router.post("/", status_code=201)
def create_order(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_customer)
):
    return OrderService.create_order(
        db=db,
        customer_id=current_user.id
    )


# -----------------------------
# Customer - View My Orders
# -----------------------------
@router.get("/")
def get_orders(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    status: str | None = Query(default=None),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_customer)
):
    return OrderService.get_orders(
        db=db,
        customer_id=current_user.id,
        page=page,
        limit=limit,
        status_filter=status
    )


# -----------------------------
# Customer - View Order by ID
# -----------------------------
@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_customer)
):
    return OrderService.get_order_by_id(
        db=db,
        order_id=order_id,
        customer_id=current_user.id
    )


# -----------------------------
# Admin - Update Order Status
# -----------------------------
@router.put("/{order_id}/status")
def update_order_status(
    order_id: int,
    status_data: OrderStatusUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    return OrderService.update_order_status(
        db=db,
        order_id=order_id,
        status_value=status_data.order_status.value
    )