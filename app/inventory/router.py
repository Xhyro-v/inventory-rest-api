from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.dependencies.auth import get_current_user, RoleChecker, allow_admin_only, allow_staff_and_admin

from app.dependencies.paginations import (
    PaginationParams,
    get_stock_service,)
from app.paginations.services import StockHistoryService

from app.paginations.schemas import PaginatedResponse
from app.inventory.schemas import StockHistoryResponse




stock_router = APIRouter(
        prefix="/v1/stock-history",
        tags=["Stock"]
)


@stock_router.get("", response_model=PaginatedResponse[StockHistoryResponse])
def get_list_stock(
        params: PaginationParams = Depends(),
        service: StockHistoryService = Depends(get_stock_service),
        access = Depends(allow_admin_only)
):
        """
        - **page** (int, default: `1`): Page number.
        - **limit** (int, default: `10`): Total data.
        """
        return service.paginate(params.page, params.limit)
