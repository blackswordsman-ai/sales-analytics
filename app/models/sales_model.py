from pydantic import BaseModel

# Schema for one sales item
class SaleItem(BaseModel):

    product: str
    price: float
    quantity: int