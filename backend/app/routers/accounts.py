from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Account
from app.schemas import AccountOut

router = APIRouter(prefix="/api/accounts", tags=["accounts"])


@router.get("", response_model=list[AccountOut])
def list_accounts(active_only: bool = False, db: Session = Depends(get_db)):
    stmt = select(Account).order_by(Account.id)
    if active_only:
        stmt = stmt.where(Account.is_active.is_(True))
    return db.scalars(stmt).all()


@router.get("/{account_id}", response_model=AccountOut)
def get_account(account_id: int, db: Session = Depends(get_db)):
    item = db.get(Account, account_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Account not found")
    return item