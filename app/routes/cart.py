from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.cart import CartCreate
from app.services.cart_service import CartService
from app.utils.roles import get_current_customer

router = APIRouter(
    prefix="/api/v1/cart",
    tags=["Shopping Cart"]
)


@router.post("/add")
def add_to_cart(
    cart: CartCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_customer)
):
    return CartService.add_to_cart(
        db=db,
        customer_id=current_user.id,
        cart_data=cart
    )


@router.get("")
def view_cart(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_customer)
):
    return CartService.get_cart(
        db=db,
        customer_id=current_user.id
    )


@router.delete("/remove/{product_id}")
def remove_from_cart(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_customer)
):
    return CartService.remove_from_cart(
        db=db,
        customer_id=current_user.id,
        product_id=product_id
    )