# BookQuote-Collector

Collect, tag, and search your favorite book quotes from the command line. Lightweight, file‑based, and hackable.

## Why
- Quick capture while reading.
- Full‑text search and simple tags.
- Plain JSONL storage for easy backup and scripting.

## Features (MVP)
- Add a quote with book, author, page, and tags.
- List and search quotes by keywords and tags.
- Export to Markdown.

## Roadmap
- SQLite backend and import/export.
- Fuzzy search and duplicates detection.
- Simple TUI.

## Usage
```bash
bookq add --book "The Hobbit" --author "J.R.R. Tolkien" --page 123 \
  --tags fantasy,bilbo --text "In a hole in the ground there lived a hobbit."

bookq list --tag fantasy

bookq search hobbit ground

bookq export md quotes.md
```

## Data Location
By default quoted data is written to `.bookq/quotes.jsonl` relative to the repository root.

## License
MIT

