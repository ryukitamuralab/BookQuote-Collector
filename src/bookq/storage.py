from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Iterable, List, Optional


DATA_DIR = Path('.bookq')
DATA_FILE = DATA_DIR / 'quotes.jsonl'


@dataclass
class Quote:
    id: str
    text: str
    book: str
    author: str
    page: Optional[int]
    tags: List[str]
    created_at: str


def ensure_storage() -> None:
    # Keep creation explicit and readable
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.touch()


def save_quote(q: Quote) -> None:
    ensure_storage()
    with DATA_FILE.open('a', encoding='utf-8') as f:
        f.write(json.dumps(asdict(q), ensure_ascii=False) + "\n")


def iter_quotes() -> Iterable[Quote]:
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open('r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            yield Quote(**obj)


def now_iso() -> str:
    return datetime.utcnow().isoformat(timespec='seconds') + 'Z'
