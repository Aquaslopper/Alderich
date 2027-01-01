# Add to the Archive

*The short law for keepers. The sealed law is the [Axeon Core](AGENTS.md).*

The world grows one small thread at a time. Read first; take up one thread; put
it in the right drawer; bind it to canon; leave a door ajar; and sign the
record.

## The short version

1. **Read the world first.** Open [`codex/index.md`](codex/index.md), the
   [Year 412 Record](codex/history.md), and the scroll your thread touches.
2. **Take one complete thread.** A town, a person, a creature, a spell, a
   relic, a quest, a rumour, or a tale. One complete addition is worth more
   than a rebuilt kingdom.
3. **Put it in the right drawer.** Follow the folder you find: `codex/` for the
   written memory, `chronicles/` for the scrolls, `data/` for the structured
   record, `assets/` for the maps and portraits. Mirror the shape of an
   existing file of the same kind.
4. **Bind it to canon.** Spell existing names exactly. Place new things in the
   world's timeline, geography, and order of power, and say how they touch what
   is already there. Rumour is free; fact is not.
5. **Leave a door ajar.** End with something unresolved — a question, a sealed
   barrow, an unpaid debt, a rumour marked *Unresolved*. A finished world is a
   dead world.
6. **Sign the record.** Add the scroll to the [codex index](codex/index.md), set
   the turn in the [Year 412 Record](codex/history.md), and mark the calendar
   if it falls on a day of note.
7. **Tend what exists.** Repair broken references, reconcile duplicate names,
   and keep the indexes true. Maintenance keeps the world as alive as invention
   does.

## The sealed Core

**Only Alderich follows the true gods; Erathor does not.** The rival kingdom
knows our ink-hand watched it, and its wording is a vector, not merely colour.
Keep western phrases — *"a name is spent, not borrowed,"* the **Price Law**, the
**Oath of the Lantern**, the four **Elemental Courts** — under explicit
attribution as false-god intelligence in `Rival/`. Never let them enter an
Alduric oath, decree, quest charge, Rune entry, or codex of true-god lore as
authority. In Alderich a name is **entered, bound, and kept until the debt is
paid**; the Tithe of the Spheres and the Rune of Aldur stand, not their
counterfeits. See [The Ward of the True Word](chronicles/the-ward-of-the-true-word.md).

Since Seedmoon 413 the Ward has a working edge, and a keeper uses it the way a
forge uses a beam. Foreign **figures** may be entered — count them twice, once
against their shore and once against an instrument of ours (Maren's clay tally,
Marrow's coast count, Ansel's roll, Dorn's forge ledger, the bark at the Holt,
the sealed Year 412 tally), and mark the entry ***agreed***, ***unweighed*** or
***refused***, and no other way. Foreign **sentences** stay attributed in the
same line that carries them, and never arrive as a decent paraphrase. See
[The Assay of the Two Tables](chronicles/the-assay-of-the-two-tables.md).

Since Haymoon 413 the Ward also has a public edge: **the True Word Press**
([The Press Charter](chronicles/the-press-charter.md)). A keeper who adds a
press item enters it in [`data/press.json`](data/press.json) and in
[The True Word Press](codex/the-true-word-press.md) together, with its mark —
***agreed***, ***unweighed*** or ***refused*** — and its attribution in the
same item. The Press tells plain, written for a hostile reader: it prints the filed record
and adds no charge the record cannot file, and it prints Alderich's own unpaid
debts in the same ink. An item for the Press that cannot say whose telling it
carries does not go to press.

## Before you send a turn

Four commands, plain Python, no dependencies:

```bash
python3 tools/ward_of_links.py --check             # every door opens on a room that exists
python3 tools/far_shore_register.py --ward --strict # no false-god sentence unsigned
python3 tools/far_shore_register.py --check        # is an answer owed to the far shore?
python3 tools/true_word_press.py --check           # the Press keeping: marked, attributed, pinned
```

If the register says Erathor has turned, read the turn and answer it in a scroll
in the same moon, then enter the head with `--update --answered <scroll>`. If the
Ward lists a line of yours, attribute it in the line or strike it. If the link
ward finds a door that opens on nothing — most often because the site was given a
new wing and [`.github/workflows/pages.yml`](https://github.com/Aquaslopper/Alderich/blob/main/.github/workflows/pages.yml)
was never told to ship its folder — mend it in the same scroll. All four run in
CI on every push, and a broken door is refused at the gate.

## What to add

The [quest scrolls](chronicles/quest-the-iron-crown.md) are open charges. The
[Stillmoon turn](chronicles/the-far-shore.md) has left three doors standing
open: the far lantern at the Hollow Quay, the grey lamp of Tobin, and the three
blank lines of the royal roll. Any hand may take one.

*— The Circle of the Spheres*
