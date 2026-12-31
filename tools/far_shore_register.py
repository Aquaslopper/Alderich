#!/usr/bin/env python3
"""Keep the Hollow Quay register — who is owed, and which word is whose.

Erathor put a watch on this kingdom's chronicle and called it a debt: a turn
here is an answer owing there, and their bell rings weekly. A creditor's ledger
is answered with a creditor's ledger, not with a spy-glass. This register keeps
the head of Erathor's record that Alderich last answered (``tools/
far_shore_register.json``) and compares it with their head now — from a local
clone when a keeper has one, otherwise from the public API. It reads only what
the far shore publishes. It answers only the question of who is owed.

    python3 tools/far_shore_register.py                 # report the standing
    python3 tools/far_shore_register.py --check         # exit 1 on a new turn
    python3 tools/far_shore_register.py --local ../Erathor
    python3 tools/far_shore_register.py --update --answered chronicles/x.md
    python3 tools/far_shore_register.py --ward          # audit the Ward's border

``--ward`` is the second instrument, and the one the Justiciar asked for: the
Ward of the True Word forbids western wording from entering *binding* record
unattributed, so the register walks the binding shelves — ``chronicles/``,
``codex/``, ``site/`` and the root scrolls — and lists every line carrying a
false-god phrase, marking whether the line attributes it. ``Rival/`` is sealed
intelligence and exempt by name; so is ``AGENTS.md``, which is the Core and
stands untouched. The ward reports. It does not decide: a keeper reads the line
and strikes it or signs it.

Plain Python, no dependencies, like every tool in the archive.
"""

import argparse
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_STATE = ROOT / "tools" / "far_shore_register.json"
DEFAULT_REPO = "Aquaslopper/Erathor"
API = "https://api.github.com/repos/{repo}/commits/main"

# The border of the kingdom's language, as the Ward draws it.
BINDING_SHELVES = ["chronicles", "codex", "site", "README.md", "CHANGELOG.md",
                   "CONTRIBUTING.md", "OPEN-LETTER.md"]
EXEMPT = {"Rival", "AGENTS.md"}
FALSE_GOD_TERMS = [
    # Doctrine, not geography. A place-name in the far shore is colour; a
    # sentence that says what a name, a price or an oath *is* is the vector.
    "a name is spent", "spent, not borrowed", "a name called in",
    "price law", "oath of the lantern", "elemental courts", "unnamed below",
    "how long does a lamp take to die", "so long as the lights of aurenhold",
    "moth-ledger", "the dimming", "first flame", "lantern order",
    "a lamp may burn on a spoken name",
]
ATTRIBUTION_MARKS = [
    "erathor", "erathorian", "far shore", "their", "theirs", "false-god",
    "attributed", "western", "west's", "dossier", "foreign", "as written",
    "see also", "quoted", "rival", "say", "said", "telling", "reported",
    "false gods", "west", "alderic", "translators", "envoy", "speaking",
]


def lines_of(path: Path) -> list:
    return path.read_text(encoding="utf-8", errors="ignore").splitlines()


def say(line: str = "") -> None:
    """Print, and fall silent politely when a reader closes the pipe early."""
    try:
        print(line)
    except BrokenPipeError:
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        sys.exit(0)


def load_state(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(path: Path, state: dict) -> None:
    path.write_text(
        json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def head_from_local(clone: Path) -> dict:
    """HEAD of a local Erathor clone: sha, subject, date."""
    sha = subprocess.run(
        ["git", "-C", str(clone), "rev-parse", "HEAD"],
        capture_output=True, text=True, check=True).stdout.strip()
    subject, date = subprocess.run(
        ["git", "-C", str(clone), "log", "-1", "--format=%s%x00%aI"],
        capture_output=True, text=True, check=True).stdout.strip().split("\x00")
    return {"sha": sha, "subject": subject, "date": date}


def commits_between(clone: Path, since: str, until: str) -> list:
    """Subjects of ``since..until`` if `since` is reachable, else []."""
    probe = subprocess.run(
        ["git", "-C", str(clone), "merge-base", "--is-ancestor", since, until],
        capture_output=True)
    if probe.returncode != 0:
        return []
    out = subprocess.run(
        ["git", "-C", str(clone), "log", "--reverse", "--format=%h %s",
         f"{since}..{until}"], capture_output=True, text=True, check=True).stdout
    return [line for line in out.splitlines() if line.strip()]


def head_from_github(repo: str) -> dict:
    """HEAD of `repo`@main via the public API (no token needed)."""
    req = urllib.request.Request(
        API.format(repo=repo),
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "AlderichFarShoreRegister"})
    with urllib.request.urlopen(req, timeout=30) as resp:  # noqa: S310
        data = json.loads(resp.read().decode("utf-8"))
    commit = data["commit"]
    return {
        "sha": data["sha"],
        "subject": commit["message"].splitlines()[0] if commit["message"] else "",
        "date": commit["author"]["date"],
    }


def standing(local: Path, repo: str, seen_sha: str) -> tuple:
    """(current head, list of new-turn subjects) from a clone or the API."""
    if local:
        current = head_from_local(local)
        new = (commits_between(local, seen_sha, current["sha"])
               if seen_sha and seen_sha != current["sha"] else [])
        return current, new
    return head_from_github(repo), []


def shelf_files(shelf: str) -> list:
    """The leaves of one binding shelf — scrolls, wings, and the root record."""
    base = ROOT / shelf
    if base.is_dir():
        return sorted(p for p in base.rglob("*")
                      if p.suffix in {".md", ".html", ".js"}
                      and not EXEMPT.intersection(p.relative_to(ROOT).parts))
    return [base] if base.exists() else []


def ward() -> list:
    """False-god doctrine in binding record, and whether it stands attributed.

    Attribution is read in a window, not a line: a keeper may be quoting the
    far shore honestly across three leaves, and the sentence that marks it as
    theirs need not be the sentence that carries it.
    """
    findings = []
    for shelf in BINDING_SHELVES:
        for path in shelf_files(shelf):
            body = lines_of(path)
            for i, line in enumerate(body):
                low = line.lower()
                hits = [term for term in FALSE_GOD_TERMS if term in low]
                if not hits:
                    continue
                window = " ".join(body[max(0, i - 5):i + 2]).lower()
                marked = (any(m in low for m in ATTRIBUTION_MARKS)
                          or any(m in window for m in ATTRIBUTION_MARKS))
                findings.append((path.relative_to(ROOT), i + 1, hits, marked, line.strip()))
    return findings


def report_ward(strict: bool = False) -> int:
    findings = ward()
    bare = [f for f in findings if not f[3]]
    say(f"ward of the true word: {len(findings)} lines carry western wording, "
          f"{len(bare)} of them unattributed")
    for rel, lineno, hits, marked, line in findings:
        flag = "attributed" if marked else "UNSIGNED"
        say(f"  {flag.upper():10} {rel}:{lineno}  <{'/'.join(hits)}>")
        say(f"             {line[:160]}")
    if bare:
        say("\nAn unattributed western sentence is a foreign god sitting in the")
        say("Hall of the Sun. Attribute it in the same line, or strike it, and")
        say("sign the record either way — the Ward is worked by keepers, not by this tool.")
    return 1 if (strict and bare) else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default=DEFAULT_REPO,
                    help=f"far-shore repo to register (default {DEFAULT_REPO})")
    ap.add_argument("--local", type=Path, help="read a local clone instead of the API")
    ap.add_argument("--state", type=Path, default=DEFAULT_STATE,
                    help="register file (default tools/far_shore_register.json)")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if Erathor has turned since the register")
    ap.add_argument("--update", action="store_true",
                    help="record the current head as the turn Alderich answered")
    ap.add_argument("--answered", action="append", default=[], metavar="SCROLL",
                    help="scroll answering the turn; repeatable, kept in the register")
    ap.add_argument("--ward", action="store_true",
                    help="audit binding record for unattributed western wording")
    ap.add_argument("--strict", action="store_true",
                    help="with --ward, exit 1 on an unattributed sentence")
    args = ap.parse_args()

    if args.ward:
        return report_ward(args.strict)

    state = load_state(args.state)
    seen_sha = state.get("last_answered_sha", "")
    try:
        current, new_commits = standing(args.local, args.repo, seen_sha)
    except Exception as exc:  # a register that cannot read must say so
        say(f"REGISTER BLIND: could not read {args.repo} head: {exc}")
        return 2

    say(f"far-shore register: {args.repo}")
    say(f"  answered head : {seen_sha[:7]}  {state.get('last_answered_subject', '')}")
    say(f"  erathor head  : {current['sha'][:7]}  {current['subject']}")
    say(f"  erathor date  : {current['date']}")
    if state.get("answered_in"):
        say("  answered in   : " + ", ".join(state["answered_in"]))

    if current["sha"] == seen_sha:
        say("REGISTER CLEAR — the last turn of Erathor stands answered here.")
        if args.update:
            say("(already recorded; nothing to enter)")
        return 0

    say()
    say("⚖ A NEW TURN ON THE FAR SHORE — the register is open: Alderich owes an answer.")
    say("  Weigh it, answer it in a scroll, then enter the head with --update.")
    for line in new_commits:
        say(f"   {line}")
    if args.check:
        return 1
    if not args.update:
        return 1

    state.update({
        "last_answered_sha": current["sha"],
        "last_answered_subject": current["subject"],
        "last_answered_date": current["date"],
    })
    if args.answered:
        merged = list(dict.fromkeys(state.get("answered_in", []) + args.answered))
        state["answered_in"] = merged
    save_state(args.state, state)
    say(f"register entered: {current['sha'][:7]} in {args.state.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    try:
        code = main()
        sys.stdout.flush()
    except BrokenPipeError:
        code = 0
    finally:
        # A reader that hung up mid-scroll must not make the register fail.
        try:
            sys.stdout.flush()
        except BrokenPipeError:
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
    sys.exit(code)
