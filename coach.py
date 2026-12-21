"""Private records, provider setup and activity input for Coach Claudio."""
import argparse
import csv
import json
import math
import os
import platform
import re
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

ROOT = Path.home() / ".coach-claudio"
LOCAL = Path(__file__).resolve().parent / ".coach-claudio"
SETUP_STEPS = {
    "ready", "sign_in", "skill_missing", "python_too_old", "use_default_environment",
    "environment_conflict", "install_venv_support", "repair_python", "create_environment",
    "repair_pip", "install_library", "check_shell", "check_permissions", "network_blocked",
}


def environment_file():
    system = platform.system().lower()
    if system == "linux" and "microsoft" in platform.release().lower():
        system = "wsl"
    if system not in {"windows", "darwin", "linux", "wsl"}:
        raise ValueError("Unknown runtime host")
    return LOCAL / f"environment-{system}.md"


def setup_notes(report):
    """Keep only software details from a check run by this same interpreter."""
    py, lib, system = report["python"], report["garminconnect"], report["system"]
    if py["executable"] != sys.executable or system["os"] != platform.system():
        raise ValueError("Use the checked Python to save the setup")
    if system["shell"] not in {"cmd", "powershell", "posix"}:
        raise ValueError("Unknown terminal")

    def version(value):
        if value is None:
            return "missing"
        if not re.fullmatch(r"[0-9][0-9A-Za-z._+-]{0,63}", value):
            raise ValueError("Invalid version")
        return value

    def item(ok, label):
        return f"- [{'x' if ok else ' '}] {label}"

    venv = sys.prefix != sys.base_prefix
    step = report.get("next_step")
    if step not in SETUP_STEPS:
        raise ValueError("Unknown setup step")
    usable = step in {"ready", "sign_in"}
    lines = [
        "# Garmin setup",
        "",
        f"Checked on {date.today()} using {system['shell']}.",
        f"Host: {platform.system()} {platform.release()}",
        "",
        item(usable, "Usable for Garmin queries" if usable else f"Setup incomplete: next step `{step}`"),
        item(py["version_ok"], f"Python {platform.python_version()}"),
        f"  - Interpreter: `{sys.executable}`",
        item(venv, "Virtual environment"),
        f"  - Folder: `{sys.prefix}`" if venv else "  - No active environment",
        item(py["pip_available"], "pip " + version(py["pip_version"])),
        item(lib["usable"], "garminconnect " + version(lib["version"])),
    ]
    return "\n".join(lines) + "\n"


def environment(action):
    path = environment_file()
    if path.parent.is_symlink() or path.is_symlink():
        raise ValueError("Invalid local setup path")
    if action == "show":
        if not path.is_file():
            raise ValueError("No Garmin setup is saved for this computer yet. Run the Garmin setup check.")
        print(path.read_text(encoding="utf-8"))
    elif action == "save":
        body = setup_notes(json.load(sys.stdin))
        path.parent.mkdir(mode=0o700, exist_ok=True)
        write_atomic(path, body, "replace" if path.exists() else "create")
        print(f"Saved {path.name}")
    else:
        raise ValueError("Use environment show or environment save")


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
    write_atomic(path, body, approval)


def write_atomic(path, body, approval):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w",
                                     encoding="utf-8") as stream:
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
    parser.add_argument("action", choices=["show", "save", "activities", "environment"])
    parser.add_argument("kind", help="record type, CSV basename, - for provider JSON, or environment show/save")
    parser.add_argument("day", nargs="?")
    parser.add_argument("--approved", choices=["create", "replace"])
    args = parser.parse_args()
    if args.action == "environment":
        environment(args.kind)
        return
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
        print(path.read_text(encoding="utf-8"))
    else:
        save(path, sys.stdin.read(), args.approved)
        print(f"Saved {path}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, AttributeError, csv.Error) as error:
        sys.exit(f"Check input or storage: {error}")
