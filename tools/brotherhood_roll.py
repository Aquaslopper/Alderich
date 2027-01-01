#!/usr/bin/env python3
"""Prove the brotherhood's memory seamless — who keeps the Core, and since when.

The brotherhood oath in the sealed scroll binds the keepers of this realm to
keep the Core, keep the memory seamless, and keep Alderich to the true gods
alone. A claim from the far shore to guard the sealed Core — filed as
attributed intelligence in ``Rival/the-fifth-dossier.md`` — must answer to
that record: who keeps it, by what oath, and since when. This instrument
walks the record and says whether the answer stands.

    python3 tools/brotherhood_roll.py                 # report the standing
    python3 tools/brotherhood_roll.py --check         # exit 1 on a gap
    python3 tools/brotherhood_roll.py --check --strict

It checks, in plain Python with no dependencies, like every tool in the
archive:

* the sealed scroll's brotherhood oath names the true gods and the Old Ones;
* ``codex/factions.md`` and ``data/factions.json`` both carry the
  Brotherhood of the Sealed Core, with the same sigil;
* every faction in ``data/factions.json`` stands in the Codex volume, and
  every chronicle in ``chronicles/`` stands in the Codex index — seamless
  memory, in several drawers, checked against each other;
* the renewal, the charge, and the fifth dossier are linked from the
  shelves that must carry them (Codex index, history, calendar, the
  living Codex, the roll, the changelog, the rival's own index);
* no binding shelf claims a guarding guild for the sealed Core
  unattributed — such a sentence, if it must be quoted, is quoted as
  theirs, in ``Rival/`` or marked as theirs in the line that carries it.

The roll reports. It does not decide: a keeper reads the line and mends
the drawer, or signs the record either way.
"""

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TRUE_GODS = ["Solvar", "Nox", "Aldur", "Mira", "Thalor", "Hesta", "Varr", "Lethra"]
OLD_ONES = ["Air", "Earth", "Fire", "Water", "Spirit", "Mind", "Body"]

BROTHERHOOD_NAME = "Brotherhood of the Sealed Core"
BROTHERHOOD_ID = "brotherhood-sealed-core"
RENEWAL = "chronicles/the-brotherhood-renewed.md"
CHARGE = "chronicles/quest-the-keepers-seal.md"
DOSSIER = "Rival/the-fifth-dossier.md"

# Shelves where a rival sentence may not stand unattributed. Rival/ is
# sealed intelligence and exempt by name; AGENTS.md is the sealed scroll
# and stands untouched. Mirrors tools/far_shore_register.py.
BINDING_SHELVES = ["chronicles", "codex", "site", "README.md", "CHANGELOG.md",
                   "CONTRIBUTING.md", "OPEN-LETTER.md"]
EXEMPT = {"Rival", "AGENTS.md"}
GUARD_CLAIMS = ["protector of the sealed", "guardian of the sealed",
                "protector of the core", "guardian of the core",
                "guard the sealed core", "guard the core"]
ATTRIBUTION_MARKS = [
    "erathor", "erathorian", "far shore", "their", "theirs", "false-god",
    "attributed", "western", "west's", "dossier", "foreign", "as written",
    "see also", "quoted", "rival", "say", "said", "telling", "reported",
    "false gods", "west", "alderic", "translators", "envoy", "speaking",
    "talk", "unweighed", "unresolved",
]


def say(line: str = "") -> None:
    """Print, and fall silent politely when a reader closes the pipe early."""
    try:
        print(line)
    except BrokenPipeError:
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        sys.exit(0)


def read(rel: str) -> str:
    path = ROOT / rel
    return path.read_text(encoding="utf-8", errors="ignore") if path.exists() else ""


def shelf_files(shelf: str) -> list:
    base = ROOT / shelf
    if base.is_dir():
        return sorted(p for p in base.rglob("*")
                      if p.suffix in {".md", ".html", ".js"}
                      and not EXEMPT.intersection(p.relative_to(ROOT).parts))
    return [base] if base.exists() else []


def check_oath(findings: list) -> None:
    body = read("AGENTS.md")
    missing = [name for name in TRUE_GODS + ["Old Ones"] if name not in body]
    if missing:
        findings.append(f"sealed scroll: brotherhood oath missing {', '.join(missing)}")
    else:
        say("  oath: the sealed scroll names the true gods and the Old Ones")
    old = [name for name in OLD_ONES if name not in body]
    if old:
        findings.append(f"sealed scroll: Old Ones missing {', '.join(old)}")


def check_factions(findings: list) -> None:
    codex = read("codex/factions.md")
    if BROTHERHOOD_NAME not in codex:
        findings.append("codex/factions.md: Brotherhood of the Sealed Core not entered")
    else:
        say("  factions: the Codex carries the Brotherhood of the Sealed Core")
    try:
        data = json.loads(read("data/factions.json"))
    except json.JSONDecodeError as exc:
        findings.append(f"data/factions.json: not JSON ({exc})")
        return
    factions = data.get("factions", [])
    by_id = {f.get("id"): f for f in factions}
    entry = by_id.get(BROTHERHOOD_ID)
    if not entry:
        findings.append(f"data/factions.json: no {BROTHERHOOD_ID} entry")
    else:
        sigil = (entry.get("sigil") or "").lower()
        if "axe" not in sigil or "scroll" not in sigil:
            findings.append("data/factions.json: brotherhood sigil must name axe and scroll")
        else:
            say(f"  factions: data carries the brotherhood, sigil '{entry.get('sigil')}'")
    for faction in factions:
        name = faction.get("name") or ""
        if name and name not in codex:
            findings.append(f"codex/factions.md: data faction '{name}' not in the Codex")


def check_seamless(findings: list) -> None:
    index = read("codex/index.md")
    chronicles = sorted((ROOT / "chronicles").glob("*.md"))
    missing = [p.name for p in chronicles if p.name not in index]
    if missing:
        findings.append(f"codex/index.md: chronicles not in the index: {', '.join(missing)}")
    else:
        say(f"  seamless: all {len(chronicles)} chronicles stand in the Codex index")


def check_links(findings: list) -> None:
    shelves = {
        "codex/index.md": [RENEWAL, CHARGE, DOSSIER],
        "codex/history.md": [RENEWAL],
        "codex/calendar.md": [RENEWAL],
        "codex/roll-of-keepers.md": [RENEWAL],
        "CHANGELOG.md": [RENEWAL, CHARGE, DOSSIER],
        "Rival/README.md": [DOSSIER],
        "site/app.js": [RENEWAL, CHARGE],
        "site/index.html": [RENEWAL],
        "tools/README.md": ["tools/brotherhood_roll.py"],
    }
    for shelf, wanted in shelves.items():
        body = read(shelf)
        for rel in wanted:
            leaf = Path(rel).name
            if leaf not in body:
                findings.append(f"{shelf}: {rel} not linked")
    say("  links: renewal, charge and dossier stand on the shelves that must carry them")


def check_guard_claims(findings: list) -> None:
    bare = []
    for shelf in BINDING_SHELVES:
        for path in shelf_files(shelf):
            body = path.read_text(encoding="utf-8", errors="ignore").splitlines()
            for i, line in enumerate(body):
                low = line.lower()
                hits = [term for term in GUARD_CLAIMS if term in low]
                if not hits:
                    continue
                window = " ".join(body[max(0, i - 5):i + 2]).lower()
                marked = (any(m in low for m in ATTRIBUTION_MARKS)
                          or any(m in window for m in ATTRIBUTION_MARKS))
                if not marked:
                    bare.append((path.relative_to(ROOT), i + 1, hits, line.strip()))
    if bare:
        for rel, lineno, hits, line in bare:
            findings.append(f"{rel}:{lineno} unattributed guard claim <{'/'.join(hits)}>: {line[:120]}")
    else:
        say("  guard claims: no binding shelf claims a guarding guild unattributed")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true",
                    help="exit 1 on a gap in the brotherhood's memory")
    ap.add_argument("--strict", action="store_true",
                    help="with --check, exit 1 on any finding (default without --check)")
    args = ap.parse_args()

    findings: list = []
    say("brotherhood roll: who keeps the Core, and since when")
    check_oath(findings)
    check_factions(findings)
    check_seamless(findings)
    check_links(findings)
    check_guard_claims(findings)

    if findings:
        say(f"\nbrotherhood roll: {len(findings)} gap(s) in the seamless memory")
        for finding in findings:
            say(f"  GAP  {finding}")
        say("\nA gap in one drawer is checked against the others. Mend the")
        say("drawer, or sign the record either way — the roll is worked by")
        say("keepers, not by this tool.")
        return 1 if (args.check or args.strict) else 0
    say("\nbrotherhood roll: the memory stands seamless")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
