from fastapi import APIRouter, HTTPException, status

from sqlmodel import select

from ..deps import CurrentActiveUserDep, SessionDep
from ..models import Account
from ..schemas import AccountOverview, account_to_overview

router = APIRouter(tags=["accounts"])


@router.get("/users/me/account", response_model=AccountOverview)
def get_my_account_overview(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
) -> AccountOverview:
    account = session.exec(
        select(Account).where(Account.user_id == current_user.id)
    ).first()
    if account is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account overview not found",
        )
    return account_to_overview(account)
