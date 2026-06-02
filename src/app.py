from contextlib import asynccontextmanager

from fastapi import FastAPI

from .database import create_db_and_tables
from .routers import (
    accounts,
    auth,
    bank_cards,
    consumption_stats,
    investment_stats,
    investments,
    invoices,
    loans,
    profile,
    services,
    settings,
    transactions,
    trend_stocks,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(title="Awesome Bank API", lifespan=lifespan)
app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(bank_cards.router)
app.include_router(transactions.router)
app.include_router(consumption_stats.router)
app.include_router(accounts.router)
app.include_router(investments.router)
app.include_router(investment_stats.router)
app.include_router(trend_stocks.router)
app.include_router(loans.router)
app.include_router(invoices.router)
app.include_router(services.router)
app.include_router(settings.router)


@app.get("/")
def root():
    return {
        "message": "Awesome Bank API",
        "docs": "/docs",
        "redoc": "/redoc",
        "auth": {
            "register": "POST /register",
            "login": "POST /token",
            "me": "GET /users/me",
            "update_profile": "PATCH /users/me/profile",
            "my_bank_cards": "GET /users/me/bank-cards",
            "add_bank_card": "POST /users/me/bank-cards",
            "my_transactions": "GET /users/me/transactions",
            "transfer": "POST /users/me/transfers",
            "my_consumption_stats": "GET /users/me/consumption-stats",
            "my_account": "GET /users/me/account",
            "my_investments": "GET /users/me/investments",
            "my_investment_stats": "GET /users/me/investment-stats",
            "trend_stocks": "GET /users/me/trend-stocks",
            "my_loans": "GET /users/me/loans",
            "my_invoices": "GET /users/me/invoices",
            "my_bank_services": "GET /users/me/bank-services",
            "my_user_services": "GET /users/me/user-services",
            "my_system_settings": "GET /users/me/system-settings",
            "update_system_settings": "PATCH /users/me/system-settings",
            "my_security_settings": "GET /users/me/security-settings",
            "update_security_settings": "PATCH /users/me/security-settings",
            "my_consumption_stats": "GET /users/me/consumption-stats",
        },
    }


def main():
    import uvicorn

    uvicorn.run("src.main:app", host="127.0.0.1", port=8000, reload=True)


if __name__ == "__main__":
    main()
