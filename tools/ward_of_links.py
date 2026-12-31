#!/usr/bin/env python3
"""Ward the archive's doors — no scroll may open on a room that is not there.

Alderich's written law says *what is written holds*. A link that 404s is the
opposite of that: a door in the archive which opens on nothing. The living
Codex in ``site/`` links out to the chronicles, the codex volumes, the sealed
dossiers and the open letters by relative path, and the Pages artifact is
assembled by ``.github/workflows/pages.yml`` — so a door can be true in the
repository and broken on the water for want of a folder in the artifact.

This tool walks the doors twice.

    python3 tools/ward_of_links.py                      # report
    python3 tools/ward_of_links.py --check              # exit 1 on a broken door
    python3 tools/ward_of_links.py --artifact pages-dist  # check the deployed tree

``--check`` resolves every relative link in the site and in every markdown
scroll against the repository. ``--artifact DIR`` resolves the same links
against a built Pages artifact, which is the tree a traveller actually
opens: it catches the folder the assembly step forgot, and any link that
points at a directory (Pages lists no shelves, so a bare folder is a 404).

Plain Python, no dependencies, like every instrument in the archive.
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Doors in the browser: the Codex page and the script that builds its wings.
SITE_FILES = ["site/index.html", "site/app.js", "404.html"]

# Assembled output is a copy of the archive, not a shelf of it: auditing the
# repository must not walk the very artifact being audited.
BUILD_DIRS = {"pages-dist", ".pages", "dist", "build", "site-dist", "__pycache__"}


def in_build(path: Path) -> bool:
    """True when a leaf stands on an assembled shelf rather than in the archive."""
    try:
        parts = path.relative_to(ROOT).parts
    except ValueError:
        return False
    return any(part in BUILD_DIRS for part in parts[:-1])


MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)")
HTML_ATTR = re.compile(r"(?:href|src)\s*=\s*\"([^\"]+)\"")
JS_HREF = re.compile(r"href\s*:\s*\"([^\"]+)\"")
DYNAMIC = ("#", "http://", "https://", "mailto:", "data:", "tel:")


# GitHub's own furniture is not a shelf of the archive: pull-request
# templates speak to the repository, never to a reader on the water.
PRIVATE_DIRS = {".git", ".github", "node_modules", ".venv"}


def iter_markdown():
    for path in sorted(ROOT.rglob("*.md")):
        if PRIVATE_DIRS.intersection(path.parts) or in_build(path):
            continue
        yield path


def doors(path: Path, text: str):
    """Yield every relative link written in one file."""
    patterns = [MD_LINK]
    if path.suffix == ".html":
        patterns.append(HTML_ATTR)
    if path.suffix == ".js":
        patterns.extend([HTML_ATTR, JS_HREF])
    seen = set()
    for pattern in patterns:
        for match in pattern.findall(text):
            raw = match.strip().strip("<>").strip("'\"")
            if not raw or raw in seen:
                continue
            if any(raw.startswith(prefix) for prefix in DYNAMIC):
                continue
            if "$" in raw or "{" in raw:      # a template, not a door yet
                continue
            seen.add(raw)
            yield raw


def resolve(source: Path, raw: str, base: Path) -> Path:
    """Where a door lands, relative to the file that carries it."""
    target = raw.split("#", 1)[0].split("?", 1)[0].strip()
    if not target:
        return source
    if target.startswith("/"):
        return (base / target.lstrip("/")).resolve()
    return (source.parent / target).resolve()


def audit(base: Path, label: str):
    """Walk every door; return (findings, opened, shelved).

    The Pages artifact mirrors the repository's layout, so a door is resolved
    once against the repo and then looked for in whichever tree is being
    audited — ``ROOT`` for the scrolls as kept, ``base`` for the shelf a
    traveller actually opens.
    """
    files = [ROOT / name for name in SITE_FILES if (ROOT / name).exists()]
    files += list(iter_markdown())
    findings, opened, shelved = [], 0, []

    for source in files:
        try:
            text = source.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = source.read_text(encoding="utf-8", errors="ignore")
        for raw in doors(source, text):
            kept = resolve(source, raw, ROOT)
            if not kept.exists():
                findings.append((source, raw, kept, "nothing there"))
                continue
            if kept.is_dir():
                # GitHub renders a folder as a shelf of files; Pages does not.
                # A folder is only a door on the water if a leaf stands in it.
                if (kept / "index.html").exists():
                    opened += 1
                elif label == "artifact":
                    findings.append((source, raw, kept, "a folder, not a door"))
                else:
                    shelved.append((source, raw, kept))
                continue
            try:
                mirrored = base / kept.relative_to(ROOT)
            except ValueError:
                findings.append((source, raw, kept, "leaves the archive"))
                continue
            if label == "artifact" and not mirrored.exists():
                findings.append((source, raw, mirrored, "not in the artifact"))
            else:
                opened += 1
    return findings, opened, shelved


def emit(line: str) -> None:
    """Print, and keep quiet when the reader closes the pipe early (`| head`)."""
    try:
        print(line)
    except BrokenPipeError:
        sys.stderr.close()
        sys.stdout.close()
        sys.exit(0)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if any door opens on nothing")
    ap.add_argument("--artifact", type=Path, metavar="DIR",
                    help="audit the doors as served from a built Pages artifact")
    ap.add_argument("--quiet", action="store_true", help="print findings only")
    args = ap.parse_args()

    label = "artifact" if args.artifact else "repo"
    base = (args.artifact if args.artifact else ROOT)
    if args.artifact and not base.is_dir():
        emit(f"WARD BLIND: no such artifact directory: {base}")
        return 2

    findings, opened, shelved = audit(base, label)

    if not args.quiet:
        emit(f"ward of links ({label}): {opened} doors true, "
              f"{len(shelved)} folders, {len(findings)} open on nothing")
    for source, raw, where, why in findings:
        emit(f"  BROKEN  {source.relative_to(ROOT)} -> {raw}  [{why}]")
    if label == "artifact" and shelved:
        for source, raw, where in shelved:
            emit(f"  SHELF   {source.relative_to(ROOT)} -> {raw}  "
                  f"(a folder: GitHub shows it, Pages will not)")

    if findings and args.check:
        emit("\nThe archive must not promise a room it does not keep. Mend the")
        emit("door, or ship the folder: the Codex links outward by design, so a")
        emit("new wing in the site needs its folder in pages.yml as well.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
