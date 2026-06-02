import secrets
from datetime import datetime, timezone
from decimal import Decimal

from fastapi import APIRouter, HTTPException, Query, status
from sqlmodel import Session, select

from ..deps import CurrentActiveUserDep, SessionDep, get_user_by_username
from ..models import (
    Account,
    BankCard,
    CardStatus,
    CardType,
    SystemSetting,
    Transaction,
    TransactionStatus,
    TransactionType,
    UserStatus,
)
from ..schemas import (
    TransactionPublic,
    TransferCreate,
    TransferPublic,
    transaction_to_public,
)

router = APIRouter(tags=["transactions"])


def _new_transaction_no() -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    return f"TXN{stamp}{secrets.token_hex(3).upper()}"


def _pick_sender_card(
    session: Session,
    user_id: int,
    bank_card_id: int | None,
    amount: Decimal,
) -> BankCard:
    query = select(BankCard).where(
        BankCard.user_id == user_id,
        BankCard.status == CardStatus.ACTIVE,
    )
    if bank_card_id is not None:
        query = query.where(BankCard.id == bank_card_id)
    else:
        query = query.where(BankCard.card_type == CardType.DEBIT)

    cards = session.exec(query.order_by(BankCard.id)).all()
    if not cards:
        if bank_card_id is not None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Bank card not found",
            )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No active debit card available for transfer",
        )

    for card in cards:
        if card.balance >= amount:
            return card

    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Insufficient balance on bank card",
    )


def _pick_recipient_card(session: Session, user_id: int) -> BankCard:
    card = session.exec(
        select(BankCard)
        .where(
            BankCard.user_id == user_id,
            BankCard.status == CardStatus.ACTIVE,
            BankCard.card_type == CardType.DEBIT,
        )
        .order_by(BankCard.id)
    ).first()
    if card is None:
        card = session.exec(
            select(BankCard)
            .where(BankCard.user_id == user_id, BankCard.status == CardStatus.ACTIVE)
            .order_by(BankCard.id)
        ).first()
    if card is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Recipient has no active bank card to receive transfer",
        )
    return card


def _currency_for_user(session: Session, user_id: int) -> str:
    settings = session.exec(
        select(SystemSetting).where(SystemSetting.user_id == user_id)
    ).first()
    return settings.currency if settings else "USD"


@router.get("/users/me/transactions", response_model=list[TransactionPublic])
def list_my_recent_transactions(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    limit: int = Query(default=20, ge=1, le=100, description="返回条数，按交易时间倒序"),
) -> list[TransactionPublic]:
    transactions = session.exec(
        select(Transaction)
        .where(Transaction.user_id == current_user.id)
        .order_by(Transaction.transaction_time.desc())
        .limit(limit)
    ).all()
    return [transaction_to_public(tx) for tx in transactions]


@router.post(
    "/users/me/transfers",
    response_model=TransferPublic,
    status_code=status.HTTP_201_CREATED,
)
def transfer_to_user(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    body: TransferCreate,
) -> TransferPublic:
    to_username = body.to_username.strip()
    if to_username == current_user.username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot transfer to yourself",
        )

    recipient = get_user_by_username(session, to_username)
    if recipient is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient user does not exist",
        )
    if recipient.status != UserStatus.ACTIVE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Recipient account is not active",
        )

    sender_card = _pick_sender_card(
        session, current_user.id, body.bank_card_id, body.amount
    )
    recipient_card = _pick_recipient_card(session, recipient.id)
    currency = _currency_for_user(session, current_user.id)
    now = datetime.now(timezone.utc)
    amount = body.amount

    sender_card.balance -= amount
    recipient_card.balance += amount

    outbound = Transaction(
        transaction_no=_new_transaction_no(),
        user_id=current_user.id,
        bank_card_id=sender_card.id,
        description=f"Transfer to {recipient.full_name} (@{recipient.username})",
        transaction_type=TransactionType.TRANSFER_OUT,
        amount=-amount,
        currency=currency,
        status=TransactionStatus.COMPLETED,
        transaction_time=now,
    )
    inbound = Transaction(
        transaction_no=_new_transaction_no(),
        user_id=recipient.id,
        bank_card_id=recipient_card.id,
        description=f"Transfer from {current_user.full_name} (@{current_user.username})",
        transaction_type=TransactionType.TRANSFER_IN,
        amount=amount,
        currency=currency,
        status=TransactionStatus.COMPLETED,
        transaction_time=now,
    )

    for user_id, delta_balance, expense_delta, income_delta, debit_delta, credit_delta in (
        (
            current_user.id,
            -amount,
            amount,
            Decimal("0"),
            amount,
            Decimal("0"),
        ),
        (
            recipient.id,
            amount,
            Decimal("0"),
            amount,
            Decimal("0"),
            amount,
        ),
    ):
        account = session.exec(
            select(Account).where(Account.user_id == user_id)
        ).first()
        if account:
            account.total_balance += delta_balance
            account.total_expense += expense_delta
            account.total_income += income_delta
            account.weekly_debit += debit_delta
            account.weekly_credit += credit_delta
            account.last_updated = now
            account.updated_at = now
            session.add(account)

    session.add(sender_card)
    session.add(recipient_card)
    session.add(outbound)
    session.add(inbound)
    session.commit()
    session.refresh(outbound)

    return TransferPublic(
        transaction=transaction_to_public(outbound),
        to_username=recipient.username,
        to_full_name=recipient.full_name,
    )
