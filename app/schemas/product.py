from pydantic import (
    BaseModel,
    Field,
    ConfigDict
)
from typing import Optional


class ProductBase(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=150
    )

    description: Optional[str] = None

    price: float = Field(
        gt=0
    )

    stock: int = Field(
        ge=0
    )

    category: str


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):

    name: Optional[str] = None

    description: Optional[str] = None

    price: Optional[float] = Field(
        default=None,
        gt=0
    )

    stock: Optional[int] = Field(
        default=None,
        ge=0
    )

    category: Optional[str] = None

    is_active: Optional[bool] = None


class ProductResponse(ProductBase):

    id: int

    is_active: bool

    model_config = ConfigDict(
        from_attributes=True
    )