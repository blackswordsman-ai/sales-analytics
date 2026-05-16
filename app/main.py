from fastapi import FastAPI

from app.routes.sales_routes import router

# Create FastAPI app
app = FastAPI(
    title="Sales Analytics API"
)

# Register routes
app.include_router(router)