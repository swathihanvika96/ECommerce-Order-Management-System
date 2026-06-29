from enum import Enum
from typing import List

from pydantic import BaseModel, ConfigDict


class OrderStatus(str, Enum):
    PENDING = "Pending"
    CONFIRMED = "Confirmed"
    CANCELLED = "Cancelled"
    DELIVERED = "Delivered"


class OrderItemResponse(BaseModel):
    product_id: int
    product_name: str
    quantity: int
    price: float
    subtotal: float


class OrderCreate(BaseModel):
    # Order will be created from the customer's cart,
    # so no request body is required.
    pass


class OrderResponse(BaseModel):
    id: int
    customer_id: int
    total_amount: float
    order_status: OrderStatus
    items: List[OrderItemResponse]

    model_config = ConfigDict(from_attributes=True)


class OrderStatusUpdate(BaseModel):
    order_status: OrderStatus