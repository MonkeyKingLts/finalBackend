from fastapi import APIRouter, Query

from sqlmodel import select

from ..deps import CurrentActiveUserDep, SessionDep
from ..models import BankService, UserService, UserServiceStatus
from ..schemas import (
    BankServicePublic,
    UserServicePublic,
    bank_service_to_public,
    user_service_to_public,
)

router = APIRouter(tags=["services"])


@router.get("/users/me/bank-services", response_model=list[BankServicePublic])
def list_my_bank_services(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
) -> list[BankServicePublic]:
    """返回当前用户已订阅的银行服务（关联 bank_services 表）。"""
    services = session.exec(
        select(BankService)
        .join(UserService, UserService.service_id == BankService.id)
        .where(UserService.user_id == current_user.id)
        .order_by(BankService.id)
    ).all()
    return [bank_service_to_public(service) for service in services]


@router.get("/users/me/user-services", response_model=list[UserServicePublic])
def list_my_user_services(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    status: UserServiceStatus | None = Query(
        default=None,
        description="订阅状态：ACTIVE / CANCELLED / EXPIRED",
    ),
) -> list[UserServicePublic]:
    statement = (
        select(UserService, BankService)
        .join(BankService, BankService.id == UserService.service_id)
        .where(UserService.user_id == current_user.id)
    )
    if status is not None:
        statement = statement.where(UserService.status == status)

    rows = session.exec(
        statement.order_by(UserService.subscribed_at.desc(), UserService.id)
    ).all()
    return [
        user_service_to_public(subscription, service)
        for subscription, service in rows
    ]
