"""
Package entrypoint.

Why this matters:
- Lets you run the assistant with: `python -m assistant`
- Keeps a standard, clean launch pattern (useful on the Pi too).
"""

from __future__ import annotations

from assistant.main import run


if __name__ == "__main__":
    run()
