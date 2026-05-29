# Bible Copier

A Python library and CLI to fetch Bible passages and copy them to your clipboard.

## Installation

```bash
pip install bible-copier
```

## CLI Usage

After installation, you can run the interactive tool:

```bash
bible-copy
```

It will prompt you for a verse reference like `John 3:16 (NIV)`.

## Library Usage

You can also use it in your own Python projects:

```python
from bible_copier import fetch_passage

parts, reference, translation = fetch_passage("John 3:16 (NIV)")
if parts:
    print("".join(parts))
```

## Dependencies

- `meaningless`
- `pyperclip`
