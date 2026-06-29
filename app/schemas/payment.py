from enum import Enum

from pydantic import BaseModel, Field, ConfigDict


class PaymentMethod(str, Enum):
    CARD = "Card"
    UPI = "UPI"
    NET_BANKING = "Net Banking"
    CASH_ON_DELIVERY = "Cash on Delivery"


class PaymentStatus(str, Enum):
    PENDING = "Pending"
    SUCCESS = "Success"
    FAILED = "Failed"


class PaymentCreate(BaseModel):

    amount: float = Field(gt=0)

    payment_method: PaymentMethod


class PaymentResponse(BaseModel):

    id: int

    order_id: int

    amount: float

    payment_method: PaymentMethod

    payment_status: PaymentStatus

    transaction_id: str | None = None

    model_config = ConfigDict(
        from_attributes=True
    )