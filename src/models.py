from datetime import date, datetime, timezone
from decimal import Decimal
from enum import Enum
from typing import Optional

from sqlalchemy import Column, Enum as SAEnum, Integer, Text

from sqlmodel import Field, Relationship, SQLModel

from .constants import DEFAULT_AVATAR_URL


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class UserStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    FROZEN = "FROZEN"


class CardType(str, Enum):
    DEBIT = "DEBIT"
    CREDIT = "CREDIT"
    SUPPLEMENTARY = "SUPPLEMENTARY"


class CardStatus(str, Enum):
    ACTIVE = "ACTIVE"
    FROZEN = "FROZEN"
    EXPIRED = "EXPIRED"
    LOST = "LOST"


class TransactionType(str, Enum):
    SHOPPING = "SHOPPING"
    TRANSFER_IN = "TRANSFER_IN"
    TRANSFER_OUT = "TRANSFER_OUT"
    SERVICE = "SERVICE"
    WITHDRAWAL = "WITHDRAWAL"
    DEPOSIT = "DEPOSIT"


class TransactionStatus(str, Enum):
    PENDING = "PENDING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"


class InvestmentStatus(str, Enum):
    HOLDING = "HOLDING"
    SOLD = "SOLD"
    PENDING = "PENDING"


class StatType(str, Enum):
    YEARLY = "YEARLY"
    MONTHLY = "MONTHLY"


class LoanType(str, Enum):
    PERSONAL = "PERSONAL"
    COMPANY = "COMPANY"
    COMMERCIAL = "COMMERCIAL"


class LoanStatus(str, Enum):
    ACTIVE = "ACTIVE"
    PAID_OFF = "PAID_OFF"
    OVERDUE = "OVERDUE"
    PENDING = "PENDING"


class InvoiceStatus(str, Enum):
    SENT = "SENT"
    PAID = "PAID"
    UNPAID = "UNPAID"
    CANCELLED = "CANCELLED"


class ServiceStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    UNAVAILABLE = "UNAVAILABLE"


class UserServiceStatus(str, Enum):
    ACTIVE = "ACTIVE"
    CANCELLED = "CANCELLED"
    EXPIRED = "EXPIRED"


class ConsumptionStatType(str, Enum):
    WEEKLY = "WEEKLY"
    MONTHLY = "MONTHLY"
    CATEGORY = "CATEGORY"


class User(SQLModel, table=True):
    __tablename__ = "users"

    id: int | None = Field(default=None, primary_key=True)
    full_name: str
    former_name: str = Field(default="", max_length=100)
    username: str
    email: str
    password_hash: str
    birth_date: date
    current_address: str
    permanent_address: str
    city: str
    state: str
    country: str = Field(default="USA")
    postal_code: str
    avatar_url: str = Field(default=DEFAULT_AVATAR_URL, max_length=2048)
    status: UserStatus = Field(default=UserStatus.ACTIVE)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    bank_cards: list["BankCard"] = Relationship(back_populates="user")
    transactions: list["Transaction"] = Relationship(back_populates="user")
    account: Optional["Account"] = Relationship(
        back_populates="user",
        sa_relationship_kwargs={"uselist": False},
    )
    investments: list["Investment"] = Relationship(back_populates="user")
    investment_stats: list["InvestmentStat"] = Relationship(back_populates="user")
    loans: list["Loan"] = Relationship(back_populates="user")
    invoices: list["Invoice"] = Relationship(back_populates="user")
    user_services: list["UserService"] = Relationship(back_populates="user")
    system_setting: Optional["SystemSetting"] = Relationship(
        back_populates="user",
        sa_relationship_kwargs={"uselist": False},
    )
    security_setting: Optional["SecuritySetting"] = Relationship(
        back_populates="user",
        sa_relationship_kwargs={"uselist": False},
    )
    consumption_stats: list["ConsumptionStat"] = Relationship(back_populates="user")


class BankCard(SQLModel, table=True):
    __tablename__ = "bank_cards"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", nullable=False)
    card_number: str = Field(max_length=255)
    card_holder: str = Field(max_length=100)
    expiry_date: date
    cvv: str = Field(max_length=255)
    bank_name: str = Field(max_length=50)
    card_type: CardType
    balance: Decimal = Field(
        default=Decimal("0.00"),
        max_digits=18,
        decimal_places=2,
        nullable=False,
    )
    credit_limit: Decimal | None = Field(
        default=None,
        max_digits=18,
        decimal_places=2,
    )
    status: CardStatus = Field(default=CardStatus.ACTIVE)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user: Optional[User] = Relationship(back_populates="bank_cards")
    transactions: list["Transaction"] = Relationship(back_populates="bank_card")


class Transaction(SQLModel, table=True):
    __tablename__ = "transactions"

    id: int | None = Field(default=None, primary_key=True)
    transaction_no: str = Field(max_length=32, unique=True, nullable=False)
    user_id: int = Field(foreign_key="users.id", nullable=False)
    bank_card_id: int = Field(foreign_key="bank_cards.id", nullable=False)
    description: str = Field(max_length=255)
    transaction_type: TransactionType = Field(
        sa_column=Column("type", SAEnum(TransactionType), nullable=False),
    )
    amount: Decimal = Field(max_digits=18, decimal_places=2, nullable=False)
    currency: str = Field(default="USD", max_length=3)
    status: TransactionStatus = Field(default=TransactionStatus.PENDING)
    transaction_time: datetime
    receipt_url: str | None = Field(default=None, max_length=255)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user: Optional[User] = Relationship(back_populates="transactions")
    bank_card: Optional[BankCard] = Relationship(back_populates="transactions")


class Account(SQLModel, table=True):
    __tablename__ = "accounts"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", unique=True, nullable=False)
    total_balance: Decimal = Field(
        default=Decimal("0.00"), max_digits=18, decimal_places=2, nullable=False
    )
    total_income: Decimal = Field(
        default=Decimal("0.00"), max_digits=18, decimal_places=2, nullable=False
    )
    total_expense: Decimal = Field(
        default=Decimal("0.00"), max_digits=18, decimal_places=2, nullable=False
    )
    total_saving: Decimal = Field(
        default=Decimal("0.00"), max_digits=18, decimal_places=2, nullable=False
    )
    weekly_debit: Decimal = Field(
        default=Decimal("0.00"), max_digits=18, decimal_places=2, nullable=False
    )
    weekly_credit: Decimal = Field(
        default=Decimal("0.00"), max_digits=18, decimal_places=2, nullable=False
    )
    version: int = Field(default=0, nullable=False)
    last_updated: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user: Optional[User] = Relationship(back_populates="account")


class Investment(SQLModel, table=True):
    __tablename__ = "investments"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", nullable=False)
    investment_name: str = Field(max_length=100)
    category: str = Field(max_length=50)
    investment_value: Decimal = Field(max_digits=18, decimal_places=2, nullable=False)
    return_rate: Decimal = Field(max_digits=5, decimal_places=2, nullable=False)
    investment_date: date
    status: InvestmentStatus = Field(default=InvestmentStatus.HOLDING)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user: Optional[User] = Relationship(back_populates="investments")


class InvestmentStat(SQLModel, table=True):
    __tablename__ = "investment_stats"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", nullable=False)
    stat_type: StatType
    period: str = Field(max_length=10)
    amount: Decimal = Field(max_digits=18, decimal_places=2, nullable=False)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user: Optional[User] = Relationship(back_populates="investment_stats")


class TrendStock(SQLModel, table=True):
    __tablename__ = "trend_stocks"

    id: int | None = Field(default=None, primary_key=True)
    stock_name: str = Field(max_length=100)
    price: Decimal = Field(max_digits=18, decimal_places=2, nullable=False)
    return_rate: Decimal = Field(max_digits=5, decimal_places=2, nullable=False)
    stock_rank: int = Field(sa_column=Column("rank", Integer, nullable=False))
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )


class Loan(SQLModel, table=True):
    __tablename__ = "loans"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", nullable=False)
    loan_type: LoanType
    loan_amount: Decimal = Field(max_digits=18, decimal_places=2, nullable=False)
    remaining_amount: Decimal = Field(max_digits=18, decimal_places=2, nullable=False)
    loan_term_months: int = Field(nullable=False)
    interest_rate: Decimal = Field(max_digits=5, decimal_places=2, nullable=False)
    monthly_payment: Decimal = Field(max_digits=18, decimal_places=2, nullable=False)
    start_date: date
    end_date: date
    status: LoanStatus = Field(default=LoanStatus.PENDING)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user: Optional[User] = Relationship(back_populates="loans")


class Invoice(SQLModel, table=True):
    __tablename__ = "invoices"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", nullable=False)
    counterparty: str = Field(max_length=100)
    amount: Decimal = Field(max_digits=18, decimal_places=2, nullable=False)
    issued_at: datetime
    status: InvoiceStatus = Field(default=InvoiceStatus.SENT)
    invoice_url: str | None = Field(default=None, max_length=255)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user: Optional[User] = Relationship(back_populates="invoices")


class BankService(SQLModel, table=True):
    __tablename__ = "bank_services"

    id: int | None = Field(default=None, primary_key=True)
    service_name: str = Field(max_length=100)
    service_type: str = Field(max_length=50)
    description: str | None = Field(default=None, sa_column=Column(Text))
    contract_type: str = Field(default="LONG_TERM", max_length=50)
    status: ServiceStatus = Field(default=ServiceStatus.AVAILABLE)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user_services: list["UserService"] = Relationship(back_populates="bank_service")


class UserService(SQLModel, table=True):
    __tablename__ = "user_services"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", nullable=False)
    service_id: int = Field(foreign_key="bank_services.id", nullable=False)
    subscribed_at: datetime = Field(default_factory=utc_now, nullable=False)
    expires_at: datetime | None = None
    status: UserServiceStatus = Field(default=UserServiceStatus.ACTIVE)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user: Optional[User] = Relationship(back_populates="user_services")
    bank_service: Optional[BankService] = Relationship(back_populates="user_services")


class SystemSetting(SQLModel, table=True):
    __tablename__ = "system_settings"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", unique=True, nullable=False)
    currency: str = Field(default="USD", max_length=3)
    timezone: str = Field(
        default="(GMT-12:00) International Date Line West",
        max_length=50,
    )
    notify_crypto: bool = Field(default=True)
    notify_merchant: bool = Field(default=False)
    notify_recommendation: bool = Field(default=True)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user: Optional[User] = Relationship(back_populates="system_setting")


class SecuritySetting(SQLModel, table=True):
    __tablename__ = "security_settings"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", unique=True, nullable=False)
    two_factor_enabled: bool = Field(default=False)
    last_password_change: datetime = Field(default_factory=utc_now, nullable=False)
    login_attempts: int = Field(default=0, nullable=False)
    lock_until: datetime | None = None
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user: Optional[User] = Relationship(back_populates="security_setting")


class ConsumptionStat(SQLModel, table=True):
    __tablename__ = "consumption_stats"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", nullable=False)
    stat_type: ConsumptionStatType
    period: str = Field(max_length=10)
    category: str | None = Field(default=None, max_length=50)
    amount: Decimal = Field(max_digits=18, decimal_places=2, nullable=False)
    percentage: Decimal | None = Field(
        default=None,
        max_digits=5,
        decimal_places=2,
    )
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(
        default_factory=utc_now,
        nullable=False,
        sa_column_kwargs={"onupdate": utc_now},
    )

    user: Optional[User] = Relationship(back_populates="consumption_stats")

