from pydantic import BaseModel, Field, ConfigDict


class CartCreate(BaseModel):

    product_id: int

    quantity: int = Field(
        gt=0,
        description="Quantity must be greater than zero"
    )


class CartResponse(BaseModel):

    id: int

    product_id: int

    product_name: str

    quantity: int

    price: float

    subtotal: float

    model_config = ConfigDict(
        from_attributes=True
    )