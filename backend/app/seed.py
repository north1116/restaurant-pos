import json
import sys
from decimal import Decimal
from pathlib import Path

from sqlalchemy import select

from app.db import SessionLocal
from app.models import FoodMenu

DEFAULT_MENU_FILE = Path(__file__).parent / "seed_data" / "default_menu.json"


def load_menu(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return json.load(f, parse_float=Decimal)


def run(path: Path = DEFAULT_MENU_FILE) -> None:
    items = load_menu(path)
    with SessionLocal() as db:
        existing = set(db.scalars(select(FoodMenu.name)))
        new_items = [
            FoodMenu(name=i["name"], price=Decimal(str(i["price"])))
            for i in items
            if i["name"] not in existing
        ]
        db.add_all(new_items)
        db.commit()
    print(f"added {len(new_items)} item(s), skipped {len(items) - len(new_items)} existing")


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_MENU_FILE)