import json
import sys
from pathlib import Path

from sqlalchemy import select

from app.db import SessionLocal
from app.models import Account

DEFAULT_FILE = Path(__file__).parent / "data" / "default_accounts.json"


def load_accounts(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return json.load(f)

def run(path: Path = DEFAULT_FILE) -> None:
    items = load_accounts(path)
    with SessionLocal() as db:
        existing = set(db.scalars(select(Account.employee_code)))
        new_items = []
        for item in items:
            code = item["employee_code"].strip()
            if code in existing:
                continue
            existing.add(code)
            new_items.append(
                Account(fullname=item["fullname"].strip(), employee_code=code)
            )
        db.add_all(new_items)
        db.commit()
    print(f"added {len(new_items)} account(s), skipped {len(items) - len(new_items)} existing")

if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FILE)