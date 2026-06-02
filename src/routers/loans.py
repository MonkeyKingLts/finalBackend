from fastapi import APIRouter, Query

from sqlmodel import select

from ..deps import CurrentActiveUserDep, SessionDep
from ..models import Loan, LoanStatus
from ..schemas import LoanPublic, loan_to_public

router = APIRouter(tags=["loans"])


@router.get("/users/me/loans", response_model=list[LoanPublic])
def list_my_loans(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    status: LoanStatus | None = Query(
        default=None,
        description="贷款状态：ACTIVE / PAID_OFF / OVERDUE / PENDING",
    ),
) -> list[LoanPublic]:
    statement = select(Loan).where(Loan.user_id == current_user.id)
    if status is not None:
        statement = statement.where(Loan.status == status)

    loans = session.exec(
        statement.order_by(Loan.start_date.desc(), Loan.id)
    ).all()
    return [loan_to_public(loan) for loan in loans]
