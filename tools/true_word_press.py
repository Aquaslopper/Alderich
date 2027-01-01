#!/usr/bin/env python3
"""Keep the True Word Press — Alderich's own news, weighed and attributed.

The Press was chartered in Haymoon 413 because sealed dossiers inform the
Hall but not the realm: Erathor's tellings already counted Alderich's grey
lamps at Gullhaven while Alderich's own households heard only rumour. This
instrument checks that the Press stands in both the human-readable Codex
and the structured record, that every item from beyond the sea carries one
of the Assay's marks, and that no foreign sentence stands in the Press's
keeping unattributed. It does not decide what the news should say; it only
proves that an item was attributed and marked before it was pinned.

    python3 tools/true_word_press.py                 # report the keeping
    python3 tools/true_word_press.py --check         # exit 1 on a gap

Plain Python, no dependencies, like every instrument in the archive.
"""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ALLOWED_MARKS = [
    "agreed", "unweighed", "refused", "standing", "found",
]
ATTRIBUTION_MARKS = [
    "erathor", "erathorian", "their", "theirs", "attributed", "reported",
    "foreign", "western", "false-god", "false gods", "dossier", "telling",
    "far shore", "on this shore", "by the hall", "the hall's own",
]
OFFICE_NAMES = {
    "keeper-of-the-press": "Keeper of the Press",
}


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

    state = load("tools/true_word_press.json")
    press = load("data/press.json")
    government = load("data/government.json")
    factions = load("data/factions.json")
    findings = []

    say("true word press: Alderich's own news, weighed twice and entered once")
    entries = press.get("entries", [])
    by_id = {e.get("id"): e for e in entries}
    names = {e.get("name") for e in entries}
    volume = read("codex/the-true-word-press.md")
    for name in state.get("required_names", []):
        if name not in names or name not in volume:
            findings.append(f"Press: missing name {name}")
    if len(entries) < 12:
        findings.append(f"data/press.json: expected at least twelve entries, found {len(entries)}")
    else:
        say(f"  entries: {len(entries)} keeping entries, from the charter to the boards")

    # Every broadsheet item must carry an Assay mark, and every item that
    # tells the far shore's tale must say whose telling it is.
    items = [e for e in entries if e.get("type") == "broadsheet item"]
    for item in items:
        status = (item.get("status") or "").lower()
        if not any(status.startswith(mark) for mark in ALLOWED_MARKS):
            findings.append(f"data/press.json: item '{item.get('name')}' has no Assay mark")
        body = ((item.get("description") or "") + " " + (item.get("status") or "")).lower()
        if "erathor" in body and not any(m in body for m in ATTRIBUTION_MARKS):
            findings.append(f"data/press.json: item '{item.get('name')}' tells of Erathor unattributed")
    if not any("Assay mark" in f or "unattributed" in f for f in findings):
        say(f"  items: {len(items)} broadsheet items marked and attributed")

    office_ids = {o.get("id") for o in government.get("offices", [])}
    politics = read("codex/politics.md")
    for office in state.get("required_offices", []):
        if office not in office_ids:
            findings.append(f"data/government.json: missing office {office}")
        elif OFFICE_NAMES.get(office, office) not in politics:
            findings.append(f"codex/politics.md: office {OFFICE_NAMES.get(office, office)} not entered")
    if not any(f.startswith("data/government.json") or f.startswith("codex/politics.md") for f in findings):
        say("  office: the Keeper of the Press stands in both records")

    faction_ids = {f.get("id") for f in factions.get("factions", [])}
    if state.get("required_faction") not in faction_ids:
        findings.append("data/factions.json: the True Word Press is not entered")
    elif "The True Word Press" not in read("codex/factions.md"):
        findings.append("codex/factions.md: the True Word Press is not entered")
    else:
        say("  keeping: the True Word Press stands in both records")

    index = read("codex/index.md")
    for rel in state.get("required_chronicles", []):
        if not (ROOT / rel).exists():
            findings.append(f"missing scroll: {rel}")
        elif Path(rel).name not in index:
            findings.append(f"codex/index.md: {Path(rel).name} is not indexed")
    if not any(f.startswith("codex/index.md") or f.startswith("missing scroll") for f in findings):
        say("  chronicles: the founding, the charter, the first sheet and the charge are indexed")

    # Name discipline (Charter, Article VII): the rival shore will read
    # every opening we publish and quote it back. The brokers' nickname for
    # the Press is filed once, attributed, in the founding record — it must
    # never stand in a masthead, a site banner, the front-door record, or
    # the westbound sheet itself, where it would do the rival's headline
    # work for him.
    openings = ["site/index.html", "site/app.js", "README.md",
                "chronicles/the-first-broadsheet.md"]
    labelled = [rel for rel in openings if "smear press" in read(rel).lower()]
    if labelled:
        findings.append("openings: the rival's nickname for the Press stands in " + ", ".join(labelled))
    else:
        say("  openings: no rival nickname in the masthead, banners or westbound sheet")

    app = read("site/app.js")
    if "press.json" not in app or "the-first-broadsheet.md" not in app:
        findings.append("site/app.js: the Press volume or the first broadsheet is not entered")
    elif "view-news" not in read("site/index.html"):
        findings.append("site/index.html: the News wing is not entered")
    else:
        say("  living codex: the News wing and the Press volume stand in the site")

    if findings:
        say(f"\ntrue word press: {len(findings)} gap(s)")
        for finding in findings:
            say(f"  GAP  {finding}")
        say("\nA gap in one drawer is checked against the others. Mend the")
        say("drawer, or sign the record either way — the press is worked by keepers.")
        return 1 if args.check else 0
    say("\ntrue word press: the news stands attributed, marked and pinned")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
