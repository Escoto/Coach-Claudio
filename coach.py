"""Private storage and activity input for the Claude Code skills."""
import argparse
import csv
import json
import math
import os
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

ROOT = Path.home() / ".coach-claudio"


def monday(day):
    value = date.fromisoformat(day)
    if value.isoformat() != day:
        raise ValueError("Use YYYY-MM-DD")
    return value - timedelta(days=value.weekday())


def record(kind, day):
    if kind == "profile" and not day:
        return ROOT / "athlete-profile.md"
    if kind in ("plan", "review") and day:
        return ROOT / (kind + "s") / f"{monday(day)}.md"
    raise ValueError("Supply a date for plans and reviews only")


def save(path, body, approval):
    if not body.strip():
        raise ValueError("Empty record")
    if approval not in ("create", "replace"):
        raise PermissionError("Approval required")
    ROOT.mkdir(mode=0o700, exist_ok=True)
    path.parent.mkdir(mode=0o700, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w") as stream:
        temp = Path(stream.name)
        try:
            stream.write(body)
            stream.close()
            if approval == "create":
                os.link(temp, path)
            else:
                if not path.is_file():
                    raise FileNotFoundError(path)
                temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


def activities(rows, day):
    result = []
    week = monday(day)
    for row in rows:
        if monday(row["date"]) != week:
            continue
        duration = float(row["duration_min"])
        sport = row["type"].strip()
        if not sport or not math.isfinite(duration) or duration < 0:
            raise ValueError("Invalid activity")
        result.append(dict(row, type=sport, duration_min=duration))
    if not result:
        raise ValueError(f"No activities for week of {week}")
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["show", "save", "activities"])
    parser.add_argument("kind", help="profile, plan, review, CSV basename or - for provider JSON")
    parser.add_argument("day", nargs="?")
    parser.add_argument("--approved", choices=["create", "replace"])
    args = parser.parse_args()
    if args.action == "activities":
        if args.kind == "-":
            rows = activities(json.load(sys.stdin), args.day)
        else:
            name = Path(args.kind)
            if name.name != args.kind or name.suffix.lower() != ".csv":
                parser.error("Use a CSV file name")
            with (ROOT / "imports" / name).open(encoding="utf-8-sig", newline="") as stream:
                rows = activities(csv.DictReader(stream, strict=True), args.day)
        print(json.dumps(rows))
        return
    path = record(args.kind, args.day)
    if args.action == "show":
        if not path.exists():
            parser.error(f"Missing {args.kind} at {path}")
        print(path.read_text())
    else:
        save(path, sys.stdin.read(), args.approved)
        print(f"Saved {path}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, AttributeError, csv.Error) as error:
        sys.exit(f"Check input or storage: {error}")
