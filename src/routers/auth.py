from datetime import timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import select

from ..deps import (
    CurrentActiveUserDep,
    SessionDep,
    get_user_by_username,
    user_to_public,
)
from ..constants import DEFAULT_AVATAR_URL
from ..models import Account, SecuritySetting, SystemSetting, User, UserStatus
from ..schemas import Token, UserPublic, UserRegister
from ..security import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    DUMMY_HASH,
    create_access_token,
    get_password_hash,
    verify_password,
)

router = APIRouter(tags=["auth"])


def authenticate_user(session: SessionDep, username: str, password: str) -> User | None:
    user = get_user_by_username(session, username)
    if not user:
        verify_password(password, DUMMY_HASH)
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user


@router.post("/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def register_user(session: SessionDep, body: UserRegister) -> User:
    if session.exec(select(User).where(User.username == body.username)).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered",
        )
    if session.exec(select(User).where(User.email == body.email)).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )

    permanent_address = body.permanent_address or body.current_address
    user = User(
        username=body.username,
        email=body.email,
        password_hash=get_password_hash(body.password),
        full_name=body.full_name,
        former_name="",
        birth_date=body.birth_date,
        current_address=body.current_address,
        permanent_address=permanent_address,
        city=body.city,
        state=body.state,
        country=body.country,
        postal_code=body.postal_code,
        avatar_url=DEFAULT_AVATAR_URL,
        status=UserStatus.ACTIVE,
    )
    session.add(user)
    session.flush()

    session.add(Account(user_id=user.id))
    session.add(SystemSetting(user_id=user.id))
    session.add(SecuritySetting(user_id=user.id))
    session.commit()
    session.refresh(user)
    return user


@router.post("/token", response_model=Token)
def login_for_access_token(
    session: SessionDep,
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
) -> Token:
    user = authenticate_user(session, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if user.status != UserStatus.ACTIVE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is not active",
        )
    access_token = create_access_token(
        data={"sub": user.username},
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    return Token(access_token=access_token, token_type="bearer")


@router.get("/users/me", response_model=UserPublic)
def read_users_me(current_user: CurrentActiveUserDep) -> UserPublic:
    return user_to_public(current_user)
