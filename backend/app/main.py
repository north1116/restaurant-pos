from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db import get_db
from app.routers import accounts, food_menus

app = FastAPI(title="Restaurant POS")
app.include_router(food_menus.router)
app.include_router(accounts.router)


@app.get("/api/health")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}