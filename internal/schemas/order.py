from uuid import UUID
from typing import Literal

from pydantic import BaseModel, Field


class OrderRequest(BaseModel):
    """
    Order request schema for creating orders.
    
    Matches the OpenAPI 3.0.3 specification exactly with:
    - UUID format for order_id
    - Regex pattern validation for customer_id (CUST-XXXXX)
    - Minimum value constraint for total_amount_cents
    - Enum validation for status
    """
    
    order_id: UUID = Field(
        description="Unique identifier for the order"
    )
    customer_id: str = Field(
        pattern=r"^CUST-[0-9]{5}$",
        description="Customer identifier in format CUST-XXXXX"
    )
    total_amount_cents: int = Field(
        ge=100,
        description="Total order amount in cents"
    )
    status: Literal["PENDING", "PROCESSING", "COMPLETED"] = Field(
        description="Current status of the order"
    )
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "order_id": "550e8400-e29b-41d4-a716-446655440000",
                "customer_id": "CUST-12345",
                "total_amount_cents": 9999,
                "status": "PENDING"
            }
        }
    }
