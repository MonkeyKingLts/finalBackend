from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, status
from sqlmodel import select

from ..deps import CurrentActiveUserDep, SessionDep, user_to_public
from ..models import SecuritySetting, User
from ..schemas import UserProfileUpdate, UserPublic
from ..security import get_password_hash

router = APIRouter(tags=["profile"])


@router.patch("/users/me/profile", response_model=UserPublic)
def update_my_profile(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    body: UserProfileUpdate,
) -> UserPublic:
    updates = body.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields to update",
        )

    if "email" in updates:
        existing = session.exec(
            select(User).where(
                User.email == updates["email"],
                User.id != current_user.id,
            )
        ).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )

    password = updates.pop("password", None)
    for field, value in updates.items():
        setattr(current_user, field, value)

    if password is not None:
        current_user.password_hash = get_password_hash(password)
        security = session.exec(
            select(SecuritySetting).where(
                SecuritySetting.user_id == current_user.id
            )
        ).first()
        if security:
            security.last_password_change = datetime.now(timezone.utc)
            session.add(security)

    current_user.updated_at = datetime.now(timezone.utc)
    session.add(current_user)
    session.commit()
    session.refresh(current_user)
    return user_to_public(current_user)
