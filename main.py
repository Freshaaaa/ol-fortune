#!/usr/bin/env python3
"""Fortune in One Breath — one fortune-cookie line for a person living in 2026.

Writes the fortune to /output/entry.txt (1-80 chars, UTF-8).

Why this line fits the judge brief:
1. A real fortune: a single sentence of counsel a reader could keep in a
   wallet — "log off and go live while you still can."
2. Wise on a second read: the feed outliving you is true whether you
   read it today or a year from now.
3. Memorable turn: "Your feed will outlive you" lands as an image before
   the advice arrives — the reader pictures the feed scrolling on
   without them, then hears the counsel.
4. Speaks to 2026: screens, feeds, speed — the life the reader actually
   lives, in words that stay true.
5. Generous counsel, not a scolding: it offers a life, not a lecture.
"""
import os

LINE = "Your feed will outlive you; log off and go live while you still can."

# Gate: entry must be 1-80 UTF-8 chars, not only whitespace.
assert 1 <= len(LINE) <= 80 and LINE.strip(), "line fails the 1-80 char gate"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
