from .auth import router as auth_router
from .products import router as product_router
from .cart import router as cart_router
from .orders import router as order_router
from .payments import router as payment_router

__all__ = [
    "auth_router",
    "product_router",
    "cart_router",
    "order_router",
    "payment_router",
]