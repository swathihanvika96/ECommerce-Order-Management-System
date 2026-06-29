from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

# Import Models
from app.models.user import User
from app.models.product import Product
from app.models.cart import Cart
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.payment import Payment

# Import Routers
from app.routes.auth import router as auth_router
from app.routes.products import router as product_router
from app.routes.cart import router as cart_router
from app.routes.orders import router as order_router
from app.routes.payments import router as payment_router

# Middleware
from app.middleware.logging import LoggingMiddleware

# Exception Handlers
from app.exceptions.handlers import register_exception_handlers


# Create Database Tables
# NOTE:
# If you are using Alembic migrations,
# comment out the next line after the initial setup.
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="E-Commerce Order Management System",
    description="Production Ready FastAPI Backend",
    version="1.0.0",
    contact={
        "name": "Swathi",
        "email": "swathi@gmail.com",
    },
    license_info={
        "name": "MIT",
    },
)

# -----------------------------
# Middleware
# -----------------------------
app.add_middleware(LoggingMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Exception Handlers
# -----------------------------
register_exception_handlers(app)

# -----------------------------
# Routers
# -----------------------------
app.include_router(auth_router)
app.include_router(product_router)
app.include_router(cart_router)
app.include_router(order_router)
app.include_router(payment_router)


@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to E-Commerce Order Management API",
        "version": "1.0.0",
        "docs": "/docs",
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "Healthy",
        "application": "E-Commerce Order Management System",
    }