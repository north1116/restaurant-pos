from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class FoodMenuOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    price: Decimal
    is_available: bool
    created_at: datetime
    updated_at: datetime

class AccountOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    fullname: str
    is_active: bool
    created_at: datetime
    updated_at: datetime