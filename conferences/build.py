"""Build the conference page.

Usage: python build.py [output.html]

Writes ../site/conferences.html by default from events.py (the events,
checked by hand) and template.html.
"""

import datetime
import json
import sys
from pathlib import Path

import events

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "site" / "conferences.html"


def main():
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else OUTPUT
    checked = datetime.date.fromisoformat(events.CHECKED)
    html = (
        (HERE / "template.html")
        .read_text(encoding="utf-8")
        .replace("__DATA__", json.dumps(events.E, ensure_ascii=False))
        .replace("__AHEAD__", json.dumps(events.AHEAD, ensure_ascii=False))
        .replace("__CHECKED__", f"{checked.day} {checked:%B %Y}")
    )
    output.write_text(html, encoding="utf-8")
    dated = sum(1 for e in events.E if e["start"])
    print(f"{output.name}: {len(events.E)} events, {dated} with dates")


if __name__ == "__main__":
    main()
