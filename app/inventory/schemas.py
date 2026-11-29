from pydantic import BaseModel, Field, ConfigDict

from app.products.enums import Reason

class ORMSchema(BaseModel):
        """Base schema agar bisa dibuat dari objek ORM."""

        model_config = ConfigDict(from_attributes=True)


class StockHistoryResponse(ORMSchema):
        id: int 
        product_id: int
        quantity_change: int
        stock_before: int
        stock_after: int
        reason: Reason
        order_id: int
        user_id: int