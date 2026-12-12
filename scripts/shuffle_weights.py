"""Gives every active link in links.csv a new random weight (1-5).

Higher weight = shows up more often. Run each morning by the daily
GitHub Action so a different set of favourites comes up each day.
Commented-out lines (paused or removed links) are left alone.
"""
import csv
import io
import random
import sys

LINKS_FILE = sys.argv[1] if len(sys.argv) > 1 else "links.csv"
WEIGHTS = [1, 1, 2, 3, 5]  # skewed so a few links get noticeably more airtime


def main():
    with open(LINKS_FILE, encoding="utf-8") as f:
        lines = f.read().splitlines()

    out = []
    for i, line in enumerate(lines):
        stripped = line.strip()
        is_data = stripped and not stripped.startswith("#") and not (i == 0 and stripped.lower().startswith("url"))
        if not is_data:
            out.append(line)
            continue
        cells = next(csv.reader(io.StringIO(stripped)))
        while len(cells) < 3:
            cells.append("")
        cells[2] = str(random.choice(WEIGHTS))
        buf = io.StringIO()
        csv.writer(buf, lineterminator="").writerow(cells)
        out.append(buf.getvalue())
        print(cells[2], cells[0])

    with open(LINKS_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
