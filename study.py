"""Command-line study log: record study hours in log.json."""
import argparse
import json
import math
import sys
from datetime import date, datetime
from pathlib import Path

LOG = Path(__file__).with_name("log.json")
EVENTS = LOG.with_name("study.log")


def positive_hours(text):
    try:
        hours = float(text)
    except ValueError:
        hours = math.nan
    if not math.isfinite(hours) or hours <= 0:
        raise argparse.ArgumentTypeError(f"hours must be a positive number, got {text!r}")
    return hours


def record(message):
    with EVENTS.open("a", encoding="utf-8") as file:
        file.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {message}\n")


def is_entry(item):
    types = {"date": str, "topic": str, "hours": (int, float)}
    return isinstance(item, dict) and all(
        isinstance(item.get(key), expected) for key, expected in types.items()
    )


def load():
    if not LOG.exists():
        return []
    try:
        entries = json.loads(LOG.read_text(encoding="utf-8-sig"))
        if isinstance(entries, list) and all(map(is_entry, entries)):
            return entries
    except ValueError:  # invalid JSON or not UTF-8
        pass
    # Microseconds keep each backup name unique, so an older backup is not overwritten.
    stamp = f"{datetime.now():%Y-%m-%d-%H%M%S-%f}"
    backup = LOG.with_name(f"log.broken-{stamp}.json")
    LOG.rename(backup)
    record(f"log.json was broken, renamed to {backup.name}")
    print(f"Warning: log.json was broken, renamed to {backup.name}", file=sys.stderr)
    return []


def main():
    parser = argparse.ArgumentParser(description="Command-line study log.")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="save an entry dated today")
    add.add_argument("topic")
    add.add_argument("hours", type=positive_hours)
    commands.add_parser("list", help="show all entries and total hours")
    args = parser.parse_args()

    entries = load()
    if args.command == "add":
        entry = {"date": date.today().isoformat(), "topic": args.topic, "hours": args.hours}
        entries.append(entry)
        # Write the whole file first, then swap it in, so log.json is never cut short.
        temp = LOG.with_suffix(".tmp")
        temp.write_text(json.dumps(entries, indent=2), encoding="utf-8")
        temp.replace(LOG)
        record(f"added {args.topic!r}, {args.hours:g} h")
        print(f"Added: {args.topic}, {args.hours:g} h")
    else:
        for entry in entries:
            print(f"{entry['date']}  {entry['topic']}  {entry['hours']:g} h")
        print(f"Total: {sum(entry['hours'] for entry in entries):g} h")


if __name__ == "__main__":
    main()
