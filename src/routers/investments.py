from fastapi import APIRouter, Query

from sqlmodel import select

from ..deps import CurrentActiveUserDep, SessionDep
from ..models import Investment, InvestmentStatus
from ..schemas import InvestmentPublic, investment_to_public

router = APIRouter(tags=["investments"])


@router.get("/users/me/investments", response_model=list[InvestmentPublic])
def list_my_investments(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    status: InvestmentStatus | None = Query(
        default=None,
        description="投资状态：HOLDING / SOLD / PENDING",
    ),
) -> list[InvestmentPublic]:
    statement = select(Investment).where(Investment.user_id == current_user.id)
    if status is not None:
        statement = statement.where(Investment.status == status)

    investments = session.exec(
        statement.order_by(Investment.investment_date.desc(), Investment.id)
    ).all()
    return [investment_to_public(item) for item in investments]
