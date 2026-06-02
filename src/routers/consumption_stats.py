from fastapi import APIRouter, Query

from sqlmodel import select

from ..deps import CurrentActiveUserDep, SessionDep
from ..models import ConsumptionStat, ConsumptionStatType
from ..schemas import ConsumptionStatPublic, consumption_stat_to_public

router = APIRouter(tags=["consumption-stats"])


@router.get("/users/me/consumption-stats", response_model=list[ConsumptionStatPublic])
def list_my_consumption_stats(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    stat_type: ConsumptionStatType | None = Query(
        default=None,
        description="统计类型：WEEKLY / MONTHLY / CATEGORY",
    ),
    period: str | None = Query(
        default=None,
        max_length=10,
        description="统计周期，如 2025-05 或 2025-W20",
    ),
) -> list[ConsumptionStatPublic]:
    statement = select(ConsumptionStat).where(
        ConsumptionStat.user_id == current_user.id
    )
    if stat_type is not None:
        statement = statement.where(ConsumptionStat.stat_type == stat_type)
    if period is not None:
        statement = statement.where(ConsumptionStat.period == period)

    stats = session.exec(
        statement.order_by(ConsumptionStat.period.desc(), ConsumptionStat.id)
    ).all()
    return [consumption_stat_to_public(stat) for stat in stats]
