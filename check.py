#!/usr/bin/env python3
"""Checks every changelog before it is pushed: Settings reads these files as they are."""
import datetime
import json
import pathlib
import re
import sys

TOOLS = {"the-line", "flux", "base", "kernel", "rinne", "kagemusha", "kokuin"}
VERSIONED = {"flux", "base", "kernel"}
problems = []


def number(version):
    return [int(n) for n in re.findall(r"\d+", version)]


here = pathlib.Path(__file__).resolve().parent
files = {p.stem: p for p in here.glob("*.json")}
for missing in TOOLS ^ set(files):
    problems.append(f"{missing}: unknown tool, or no file for it")

for tool in sorted(TOOLS & set(files)):
    data = json.loads(files[tool].read_text(encoding="utf-8"))
    if data.get("id") != tool or not data.get("name"):
        problems.append(f"{tool}: id or name")
    entries = data.get("entries", [])
    if not entries:
        problems.append(f"{tool}: no entry")
    for i, entry in enumerate(entries):
        where = f"{tool} {entry.get('release', entry.get('date'))}"
        if set(entry) - {"date", "release", "plain", "technical"}:
            problems.append(f"{where}: unknown key")
        datetime.date.fromisoformat(entry["date"])
        if (tool in VERSIONED) != ("release" in entry):
            problems.append(f"{where}: release is for {', '.join(sorted(VERSIONED))} only, and always there")
        if "release" in entry and not re.fullmatch(r"\d\d\.\d\d(-\d+)?", entry["release"]):
            problems.append(f"{where}: release is written YY.MM or YY.MM-N")
        for side in ("plain", "technical"):
            lines = entry.get(side, [])
            if not 1 <= len(lines) <= 6:
                problems.append(f"{where}: {side} has 1 to 6 sentences")
            for line in lines:
                if not line.endswith(".") or "\u2014" in line or line != line.strip():
                    problems.append(f"{where}: {side}: full stop at the end, no em dash: {line}")
                if side == "plain" and len(line) > 130:
                    problems.append(f"{where}: too long for the plain side: {line}")
        if i:
            newer = entries[i - 1]
            key = "release" if tool in VERSIONED else "date"
            if number(newer[key]) <= number(entry[key]) or newer["date"] < entry["date"]:
                problems.append(f"{where}: newest first, each one once")

print("\n".join(problems) or "every changelog is fine")
sys.exit(bool(problems))
