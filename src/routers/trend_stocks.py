from fastapi import APIRouter, Query

from sqlmodel import select

from ..deps import CurrentActiveUserDep, SessionDep
from ..models import TrendStock
from ..schemas import TrendStockPublic, trend_stock_to_public

router = APIRouter(tags=["trend-stocks"])


@router.get("/users/me/trend-stocks", response_model=list[TrendStockPublic])
def list_trend_stocks(
    _current_user: CurrentActiveUserDep,
    session: SessionDep,
    limit: int = Query(default=10, ge=1, le=50, description="返回条数，按排名升序"),
) -> list[TrendStockPublic]:
    """趋势股为全平台榜单（表无 user_id），登录用户均可查看。"""
    stocks = session.exec(
        select(TrendStock).order_by(TrendStock.stock_rank).limit(limit)
    ).all()
    return [trend_stock_to_public(stock) for stock in stocks]
