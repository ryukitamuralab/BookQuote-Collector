from __future__ import annotations

import argparse
import re
import sys
import uuid
from pathlib import Path
from typing import List

from .storage import Quote, save_quote, iter_quotes, now_iso


def parse_tags(raw: str | None) -> List[str]:
    if not raw:
        return []
    return [t.strip() for t in re.split(r"[;,]", raw) if t.strip()]


def cmd_add(args: argparse.Namespace) -> int:
    q = Quote(
        id=str(uuid.uuid4()),
        text=args.text,
        book=args.book,
        author=args.author,
        page=args.page,
        tags=parse_tags(args.tags),
        created_at=now_iso(),
    )
    save_quote(q)
    print(q.id)
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    tag = args.tag
    for q in iter_quotes():
        if tag and tag not in q.tags:
            continue
        print(f"[{q.id[:8]}] {q.book} — {q.author} :: {q.text}")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    terms = [t.lower() for t in args.terms]
    for q in iter_quotes():
        blob = " ".join([q.text, q.book, q.author, " ".join(q.tags)]).lower()
        if all(t in blob for t in terms):
            print(f"[{q.id[:8]}] {q.book} — {q.author} :: {q.text}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    out = Path(args.path)
    with out.open('w', encoding='utf-8') as f:
        for q in iter_quotes():
            tag_s = ", ".join(q.tags)
            f.write(f"- {q.text} (— {q.author}, {q.book}, p.{q.page or '?'}; [{tag_s}])\n")
    print(str(out))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="bookq", description="Book Quote Collector")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add", help="add a new quote")
    a.add_argument("--book", required=True)
    a.add_argument("--author", required=True)
    a.add_argument("--page", type=int)
    a.add_argument("--tags")
    a.add_argument("--text", required=True)
    a.set_defaults(func=cmd_add)

    l = sub.add_parser("list", help="list quotes")
    l.add_argument("--tag")
    l.set_defaults(func=cmd_list)

    s = sub.add_parser("search", help="search quotes")
    s.add_argument("terms", nargs='+')
    s.set_defaults(func=cmd_search)

    e = sub.add_parser("export", help="export quotes to markdown")
    e.add_argument("fmt", choices=["md"])
    e.add_argument("path")
    e.set_defaults(func=cmd_export)

    return p


def main(argv: List[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    p = build_parser()
    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

