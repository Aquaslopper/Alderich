# ⚜ The Archive of Alderich

> *“Know the realm before you claim it.”* — inscription above the gates of Alderhelm

Welcome, traveler, to the living archive of the kingdom of **Alderich**, a realm of steel, sorcery, and older shadows on the continent of Valmoran. This repository is not a manual — it is the **royal codex**, the gathered memory of a world: its gods, its monsters, its heroes, and the long dread of its fallen south.

This is a work of worldbuilding in the spirit of classic fantasy role-playing — candle-lit taverns, nine spheres of magic, dragons in the high peaks, and the slow creep of an undead south. Everything here is fiction, and everything here is *yours to expand*.

## How the realm is organized

- `codex/` — the written chronicles and lore of the realm: history, geography, factions, magic, the pantheon, the bestiary, its heroes, and its relics.
- `data/` — the realm expressed as structured game data (spells, monsters, artifacts, heroes, factions, towns) in JSON, ready to power a game, a wiki, or the codex viewer.
- `assets/` — maps and portraiture of the realm.
- `chronicles/` — in-world fiction: decrees, legends, and quest scrolls discovered within the archive.
- `site/` — a small, build-free viewer that reads `data/` and lets you browse the codex in your browser.

## Open the realm

From the repository root, serve the viewer (serving the root lets `/data` and `/assets` resolve):

```bash
python3 -m http.server 8000
```

Then open the preview at `/site/` and wander the spells, monsters, and artifacts of Alderich.

*Long may the Crown hold. — Scribed by the Circle of the Spheres, Year 412 of the Fourth Age.*
