#!/usr/bin/env python3
"""Keep the Greenmoon Hearth Roll and the Drawer Watch.

The Greenmoon Compact joins several keepings: the names of the lost, the
Spire's licence drawers, the Keepers of the Hearth Roll, Hearthcross and the
Roll of Nine Hearths. This instrument checks that those keepings stand in
both the human-readable Codex and the structured record. It does not decide
whether the Crown has paid its debt; it only proves that the keeping was
entered in every drawer that must carry it.

    python3 tools/hearth_roll.py                 # report the keeping
    python3 tools/hearth_roll.py --check         # exit 1 on a gap

Plain Python, no dependencies, like every instrument in the archive.
"""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "tools" / "hearth_roll.json"


def read(rel: str) -> str:
    path = ROOT / rel
    return path.read_text(encoding="utf-8", errors="ignore") if path.exists() else ""


def load(rel: str) -> dict:
    return json.loads(read(rel))


def say(line: str = "") -> None:
    try:
        print(line)
    except BrokenPipeError:
        sys.exit(0)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="exit 1 on a gap")
    args = ap.parse_args()

    state = load("tools/hearth_roll.json")
    hearth = load("data/hearth.json")
    government = load("data/government.json")
    towns = load("data/towns.json")
    factions = load("data/factions.json")
    artifacts = load("data/artifacts.json")
    findings = []

    say("greenmoon keeping: the Hearth Roll and the Drawer Watch")
    entries = hearth.get("entries", [])
    by_id = {e.get("id"): e for e in entries}
    names = {e.get("name") for e in entries}
    for name in state.get("required_names", []):
        if name not in names or name not in read("codex/hearth-roll.md"):
            findings.append(f"Hearth Roll: missing name {name}")
    if len(entries) < 9:
        findings.append(f"data/hearth.json: expected at least nine entries, found {len(entries)}")
    else:
        say(f"  names: {len(state.get('required_names', []))} lost names entered; {len(entries)} keeping entries")

    office_ids = {o.get("id") for o in government.get("offices", [])}
    office_names = {
        "keeper-hearth-roll": "Keeper of the Hearth Roll",
        "warden-drawer-watch": "Warden of the Drawer Watch",
    }
    politics = read("codex/politics.md")
    for office in state.get("required_offices", []):
        if office not in office_ids:
            findings.append(f"data/government.json: missing office {office}")
        elif office_names.get(office, office) not in politics:
            findings.append(f"codex/politics.md: office {office_names.get(office, office)} not entered")
    if not any(f.startswith("data/government.json") or f.startswith("codex/politics.md") for f in findings):
        say("  offices: Keeper of the Hearth Roll and Warden of the Drawer Watch stand in both records")

    town_ids = {t.get("id") for t in towns.get("towns", [])}
    if state.get("required_town") not in town_ids:
        findings.append("data/towns.json: Hearthcross is not entered")
    elif "Hearthcross" not in read("codex/geography.md"):
        findings.append("codex/geography.md: Hearthcross is not entered")
    else:
        say("  settlement: Hearthcross stands in the towns and in Geography")

    faction_ids = {f.get("id") for f in factions.get("factions", [])}
    if state.get("required_faction") not in faction_ids:
        findings.append("data/factions.json: Keepers of the Hearth Roll is not entered")
    elif "The Keepers of the Hearth Roll" not in read("codex/factions.md"):
        findings.append("codex/factions.md: Keepers of the Hearth Roll is not entered")
    else:
        say("  keeping: the Keepers of the Hearth Roll stand in both records")

    artifact_ids = {a.get("id") for a in artifacts.get("artifacts", [])}
    if state.get("required_artifact") not in artifact_ids:
        findings.append("data/artifacts.json: the Roll of Nine Hearths is not entered")
    elif "The Roll of Nine Hearths" not in read("codex/artifacts.md"):
        findings.append("codex/artifacts.md: the Roll of Nine Hearths is not entered")
    else:
        say("  relic: the Roll of Nine Hearths stands in both records")

    index = read("codex/index.md")
    for rel in state.get("required_chronicles", []):
        if not (ROOT / rel).exists():
            findings.append(f"missing scroll: {rel}")
        elif Path(rel).name not in index:
            findings.append(f"codex/index.md: {Path(rel).name} is not indexed")
    if not any(f.startswith("codex/index.md") or f.startswith("missing scroll") for f in findings):
        say("  chronicles: the Compact, the watch, the charter and both charges are indexed")

    if findings:
        say(f"\ngreenmoon keeping: {len(findings)} gap(s)")
        for finding in findings:
            say(f"  GAP  {finding}")
        say("\nA gap in one drawer is checked against the others. Mend the")
        say("drawer, or sign the record either way — the roll is worked by keepers.")
        return 1 if args.check else 0
    say("\ngreenmoon keeping: the Hearth Roll and the Drawer Watch stand seamless")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
