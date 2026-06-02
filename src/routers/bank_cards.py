from fastapi import APIRouter, HTTPException, status
from sqlmodel import select

from ..deps import CurrentActiveUserDep, SessionDep
from ..models import BankCard, CardType
from ..schemas import (
    BankCardCreate,
    BankCardPublic,
    bank_card_to_public,
    store_sensitive,
)

router = APIRouter(tags=["bank-cards"])


@router.get("/users/me/bank-cards", response_model=list[BankCardPublic])
def list_my_bank_cards(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
) -> list[BankCardPublic]:
    cards = session.exec(
        select(BankCard)
        .where(BankCard.user_id == current_user.id)
        .order_by(BankCard.id)
    ).all()
    return [bank_card_to_public(card) for card in cards]


@router.post(
    "/users/me/bank-cards",
    response_model=BankCardPublic,
    status_code=status.HTTP_201_CREATED,
)
def create_my_bank_card(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    body: BankCardCreate,
) -> BankCardPublic:
    if body.card_type == CardType.CREDIT and body.credit_limit is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="credit_limit is required for credit cards",
        )
    if body.card_type != CardType.CREDIT and body.credit_limit is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="credit_limit is only allowed for credit cards",
        )

    card = BankCard(
        user_id=current_user.id,
        card_number=store_sensitive(body.card_number),
        card_holder=body.card_holder,
        expiry_date=body.expiry_date,
        cvv=store_sensitive(body.cvv),
        bank_name=body.bank_name,
        card_type=body.card_type,
        balance=body.balance,
        credit_limit=body.credit_limit,
        status=body.status,
    )
    session.add(card)
    session.commit()
    session.refresh(card)
    return bank_card_to_public(card)
