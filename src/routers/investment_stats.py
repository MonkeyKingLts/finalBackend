from fastapi import APIRouter, Query

from sqlmodel import select

from ..deps import CurrentActiveUserDep, SessionDep
from ..models import InvestmentStat, StatType
from ..schemas import InvestmentStatPublic, investment_stat_to_public

router = APIRouter(tags=["investment-stats"])


@router.get("/users/me/investment-stats", response_model=list[InvestmentStatPublic])
def list_my_investment_stats(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    stat_type: StatType | None = Query(
        default=None,
        description="统计类型：YEARLY / MONTHLY",
    ),
    period: str | None = Query(
        default=None,
        max_length=10,
        description="统计周期，如 2025 或 2025-05",
    ),
) -> list[InvestmentStatPublic]:
    statement = select(InvestmentStat).where(
        InvestmentStat.user_id == current_user.id
    )
    if stat_type is not None:
        statement = statement.where(InvestmentStat.stat_type == stat_type)
    if period is not None:
        statement = statement.where(InvestmentStat.period == period)

    stats = session.exec(
        statement.order_by(InvestmentStat.period.desc(), InvestmentStat.id)
    ).all()
    return [investment_stat_to_public(stat) for stat in stats]
