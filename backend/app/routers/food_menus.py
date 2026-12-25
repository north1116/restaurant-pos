from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import FoodMenu
from app.schemas import FoodMenuOut

router = APIRouter(prefix="/api/food-menus", tags=["food-menus"])


@router.get("", response_model=list[FoodMenuOut])
def list_food_menus(available_only: bool = False, db: Session = Depends(get_db)):
    stmt = select(FoodMenu).order_by(FoodMenu.id)
    if available_only:
        stmt = stmt.where(FoodMenu.is_available.is_(True))
    return db.scalars(stmt).all()


@router.get("/{food_menu_id}", response_model=FoodMenuOut)
def get_food_menu(food_menu_id: int, db: Session = Depends(get_db)):
    item = db.get(FoodMenu, food_menu_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Food menu not found")
    return item