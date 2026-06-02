from fastapi import APIRouter, Query

from sqlmodel import select

from ..deps import CurrentActiveUserDep, SessionDep
from ..models import Invoice, InvoiceStatus
from ..schemas import InvoicePublic, invoice_to_public

router = APIRouter(tags=["invoices"])


@router.get("/users/me/invoices", response_model=list[InvoicePublic])
def list_my_invoices(
    session: SessionDep,
    current_user: CurrentActiveUserDep,
    status: InvoiceStatus | None = Query(
        default=None,
        description="发票状态：SENT / PAID / UNPAID / CANCELLED",
    ),
) -> list[InvoicePublic]:
    statement = select(Invoice).where(Invoice.user_id == current_user.id)
    if status is not None:
        statement = statement.where(Invoice.status == status)

    invoices = session.exec(
        statement.order_by(Invoice.issued_at.desc(), Invoice.id)
    ).all()
    return [invoice_to_public(invoice) for invoice in invoices]
