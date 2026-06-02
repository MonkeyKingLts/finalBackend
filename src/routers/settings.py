from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, status
from sqlmodel import select

from ..deps import CurrentActiveUserDep, SessionDep
from ..models import SecuritySetting, SystemSetting
from ..schemas import (
    SecuritySettingPublic,
    SecuritySettingUpdate,
    SystemSettingPublic,
    SystemSettingUpdate,
)

router = APIRouter(tags=["settings"])


@router.get("/users/me/system-settings", response_model=SystemSettingPublic)
def get_my_system_settings(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
) -> SystemSetting:
    settings = session.exec(
        select(SystemSetting).where(SystemSetting.user_id == current_user.id)
    ).first()
    if settings is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="System settings not found",
        )
    return settings


@router.patch("/users/me/system-settings", response_model=SystemSettingPublic)
def update_my_system_settings(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    body: SystemSettingUpdate,
) -> SystemSetting:
    settings = session.exec(
        select(SystemSetting).where(SystemSetting.user_id == current_user.id)
    ).first()
    if settings is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="System settings not found",
        )

    updates = body.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields to update",
        )

    for field, value in updates.items():
        setattr(settings, field, value)

    settings.updated_at = datetime.now(timezone.utc)
    session.add(settings)
    session.commit()
    session.refresh(settings)
    return settings


@router.get("/users/me/security-settings", response_model=SecuritySettingPublic)
def get_my_security_settings(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
) -> SecuritySetting:
    settings = session.exec(
        select(SecuritySetting).where(SecuritySetting.user_id == current_user.id)
    ).first()
    if settings is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Security settings not found",
        )
    return settings


@router.patch("/users/me/security-settings", response_model=SecuritySettingPublic)
def update_my_security_settings(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    body: SecuritySettingUpdate,
) -> SecuritySetting:
    settings = session.exec(
        select(SecuritySetting).where(SecuritySetting.user_id == current_user.id)
    ).first()
    if settings is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Security settings not found",
        )

    updates = body.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields to update",
        )

    for field, value in updates.items():
        setattr(settings, field, value)

    settings.updated_at = datetime.now(timezone.utc)
    session.add(settings)
    session.commit()
    session.refresh(settings)
    return settings
