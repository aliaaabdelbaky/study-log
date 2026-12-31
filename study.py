"""Command-line study log: record study hours in log.json."""
import argparse
import json
import math
from datetime import date
from pathlib import Path

LOG = Path(__file__).with_name("log.json")


def positive_hours(text):
    try:
        hours = float(text)
    except ValueError:
        hours = math.nan
    if not math.isfinite(hours) or hours <= 0:
        raise argparse.ArgumentTypeError(f"hours must be a positive number, got {text!r}")
    return hours


def load():
    if not LOG.exists():
        return []
    return json.loads(LOG.read_text(encoding="utf-8"))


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
        LOG.write_text(json.dumps(entries, indent=2), encoding="utf-8")
        print(f"Added: {args.topic}, {args.hours:g} h")
    else:
        for entry in entries:
            print(f"{entry['date']}  {entry['topic']}  {entry['hours']:g} h")
        print(f"Total: {sum(entry['hours'] for entry in entries):g} h")


if __name__ == "__main__":
    main()
