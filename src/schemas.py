from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, EmailStr, Field

from .models import (
    Account,
    BankCard,
    BankService,
    CardStatus,
    CardType,
    ConsumptionStat,
    ConsumptionStatType,
    Investment,
    InvestmentStatus,
    InvestmentStat,
    Invoice,
    InvoiceStatus,
    Loan,
    LoanStatus,
    LoanType,
    SecuritySetting,
    ServiceStatus,
    StatType,
    SystemSetting,
    TrendStock,
    UserService,
    UserServiceStatus,
    Transaction,
    TransactionStatus,
    TransactionType,
    UserStatus,
)


class UserRegister(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    full_name: str = Field(max_length=100)
    birth_date: date
    current_address: str
    permanent_address: str | None = None
    city: str = Field(max_length=50)
    state: str = Field(max_length=50)
    country: str = Field(default="USA", max_length=50)
    postal_code: str = Field(max_length=20)


class UserProfileUpdate(BaseModel):
    full_name: str | None = Field(default=None, max_length=100)
    former_name: str | None = Field(default=None, max_length=100)
    email: EmailStr | None = None
    password: str | None = Field(default=None, min_length=8, max_length=128)
    birth_date: date | None = None
    current_address: str | None = None
    permanent_address: str | None = None
    city: str | None = Field(default=None, max_length=50)
    state: str | None = Field(default=None, max_length=50)
    postal_code: str | None = Field(default=None, max_length=20)
    country: str | None = Field(default=None, max_length=50)
    avatar_url: str | None = Field(default=None, max_length=255)


class UserPublic(BaseModel):
    id: int
    username: str
    email: str
    full_name: str
    former_name: str
    birth_date: date
    current_address: str
    permanent_address: str
    city: str
    state: str
    country: str
    postal_code: str
    avatar_url: str | None = None
    status: UserStatus
    created_at: datetime

    model_config = {"from_attributes": True}


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None


class BankCardCreate(BaseModel):
    card_number: str = Field(min_length=8, max_length=32)
    card_holder: str = Field(min_length=1, max_length=100)
    expiry_date: date
    cvv: str = Field(min_length=3, max_length=4)
    bank_name: str = Field(min_length=1, max_length=50)
    card_type: CardType
    balance: Decimal = Field(default=Decimal("0.00"), ge=0)
    credit_limit: Decimal | None = Field(default=None, ge=0)
    status: CardStatus = CardStatus.ACTIVE


def store_sensitive(value: str) -> str:
    return f"enc_{value}"


class BankCardPublic(BaseModel):
    id: int
    card_number_masked: str
    card_holder: str
    expiry_date: date
    bank_name: str
    card_type: CardType
    balance: Decimal
    credit_limit: Decimal | None
    status: CardStatus
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


def mask_card_number(card_number: str) -> str:
    digits = "".join(c for c in card_number if c.isdigit())
    if len(digits) >= 4:
        return f"****{digits[-4:]}"
    return "****"


def bank_card_to_public(card: BankCard) -> BankCardPublic:
    return BankCardPublic(
        id=card.id,
        card_number_masked=mask_card_number(card.card_number),
        card_holder=card.card_holder,
        expiry_date=card.expiry_date,
        bank_name=card.bank_name,
        card_type=card.card_type,
        balance=card.balance,
        credit_limit=card.credit_limit,
        status=card.status,
        created_at=card.created_at,
        updated_at=card.updated_at,
    )


class TransactionPublic(BaseModel):
    id: int
    transaction_no: str
    bank_card_id: int
    description: str
    transaction_type: TransactionType
    amount: Decimal
    currency: str
    status: TransactionStatus
    transaction_time: datetime
    receipt_url: str | None

    model_config = {"from_attributes": True}


def transaction_to_public(tx: Transaction) -> TransactionPublic:
    return TransactionPublic(
        id=tx.id,
        transaction_no=tx.transaction_no,
        bank_card_id=tx.bank_card_id,
        description=tx.description,
        transaction_type=tx.transaction_type,
        amount=tx.amount,
        currency=tx.currency,
        status=tx.status,
        transaction_time=tx.transaction_time,
        receipt_url=tx.receipt_url,
    )


class TransferCreate(BaseModel):
    to_username: str = Field(min_length=1, max_length=50)
    amount: Decimal = Field(gt=0, max_digits=18, decimal_places=2)
    bank_card_id: int | None = Field(
        default=None,
        description="付款银行卡 ID；不传则使用首张可用借记卡",
    )


class TransferPublic(BaseModel):
    transaction: TransactionPublic
    to_username: str
    to_full_name: str


class ConsumptionStatPublic(BaseModel):
    id: int
    stat_type: ConsumptionStatType
    period: str
    category: str | None
    amount: Decimal
    percentage: Decimal | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


def consumption_stat_to_public(stat: ConsumptionStat) -> ConsumptionStatPublic:
    return ConsumptionStatPublic(
        id=stat.id,
        stat_type=stat.stat_type,
        period=stat.period,
        category=stat.category,
        amount=stat.amount,
        percentage=stat.percentage,
        created_at=stat.created_at,
        updated_at=stat.updated_at,
    )


class AccountOverview(BaseModel):
    id: int
    total_balance: Decimal
    total_income: Decimal
    total_expense: Decimal
    total_saving: Decimal
    weekly_debit: Decimal
    weekly_credit: Decimal
    version: int
    last_updated: datetime
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


def account_to_overview(account: Account) -> AccountOverview:
    return AccountOverview.model_validate(account)


class InvestmentPublic(BaseModel):
    id: int
    investment_name: str
    category: str
    investment_value: Decimal
    return_rate: Decimal
    investment_date: date
    status: InvestmentStatus
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


def investment_to_public(investment: Investment) -> InvestmentPublic:
    return InvestmentPublic.model_validate(investment)


class InvestmentStatPublic(BaseModel):
    id: int
    stat_type: StatType
    period: str
    amount: Decimal
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


def investment_stat_to_public(stat: InvestmentStat) -> InvestmentStatPublic:
    return InvestmentStatPublic.model_validate(stat)


class TrendStockPublic(BaseModel):
    id: int
    stock_name: str
    price: Decimal
    return_rate: Decimal
    stock_rank: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


def trend_stock_to_public(stock: TrendStock) -> TrendStockPublic:
    return TrendStockPublic(
        id=stock.id,
        stock_name=stock.stock_name,
        price=stock.price,
        return_rate=stock.return_rate,
        stock_rank=stock.stock_rank,
        created_at=stock.created_at,
        updated_at=stock.updated_at,
    )


class LoanPublic(BaseModel):
    id: int
    loan_type: LoanType
    loan_amount: Decimal
    remaining_amount: Decimal
    loan_term_months: int
    interest_rate: Decimal
    monthly_payment: Decimal
    start_date: date
    end_date: date
    status: LoanStatus
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


def loan_to_public(loan: Loan) -> LoanPublic:
    return LoanPublic.model_validate(loan)


class InvoicePublic(BaseModel):
    id: int
    counterparty: str
    amount: Decimal
    issued_at: datetime
    status: InvoiceStatus
    invoice_url: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


def invoice_to_public(invoice: Invoice) -> InvoicePublic:
    return InvoicePublic.model_validate(invoice)


class BankServicePublic(BaseModel):
    id: int
    service_name: str
    service_type: str
    description: str | None
    contract_type: str
    status: ServiceStatus
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


def bank_service_to_public(service: BankService) -> BankServicePublic:
    return BankServicePublic.model_validate(service)


class UserServicePublic(BaseModel):
    id: int
    service_id: int
    service_name: str
    service_type: str
    contract_type: str
    subscribed_at: datetime
    expires_at: datetime | None
    status: UserServiceStatus
    created_at: datetime
    updated_at: datetime


class SystemSettingUpdate(BaseModel):
    currency: str | None = Field(default=None, max_length=3)
    timezone: str | None = Field(default=None, max_length=50)
    notify_crypto: bool | None = None
    notify_merchant: bool | None = None
    notify_recommendation: bool | None = None


class SystemSettingPublic(BaseModel):
    id: int
    currency: str
    timezone: str
    notify_crypto: bool
    notify_merchant: bool
    notify_recommendation: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class SecuritySettingUpdate(BaseModel):
    two_factor_enabled: bool | None = None


class SecuritySettingPublic(BaseModel):
    id: int
    two_factor_enabled: bool
    last_password_change: datetime
    login_attempts: int
    lock_until: datetime | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


def user_service_to_public(
    subscription: UserService,
    service: BankService,
) -> UserServicePublic:
    return UserServicePublic(
        id=subscription.id,
        service_id=subscription.service_id,
        service_name=service.service_name,
        service_type=service.service_type,
        contract_type=service.contract_type,
        subscribed_at=subscription.subscribed_at,
        expires_at=subscription.expires_at,
        status=subscription.status,
        created_at=subscription.created_at,
        updated_at=subscription.updated_at,
    )
