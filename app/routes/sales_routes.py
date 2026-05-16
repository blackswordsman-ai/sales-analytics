from fastapi import APIRouter
from typing import List

from app.models.sales_model import SaleItem
from app.services.analytics_service import calculate_analytics

router = APIRouter()

# Temporary database
sales_db = []

# Home route
@router.get("/")
def home():

    return {
        "message": "Sales Analytics API Running"
    }

# Add sales data
@router.post("/sales")
def add_sales(data: List[SaleItem]):

    global sales_db

    # Convert objects to dictionary
    sales_db = [item.dict() for item in data]

    return {
        "message": "Sales data stored",
        "items": len(sales_db)
    }

# Analytics route
@router.get("/analytics")
def analytics():

    if not sales_db:

        return {
            "error": "No sales data found"
        }

    result = calculate_analytics(sales_db)

    return result