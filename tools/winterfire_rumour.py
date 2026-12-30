#!/usr/bin/env python3
"""Winterfire rumours, quest hooks, lamp-names & dead crowns for Alderich.

Roll a tavern rumour to pin on the board, a full quest hook to hand to
sworn heroes, a Veil lamp name for the Lamp Shore, or a dead crown for
the Mournlands. Places and prices are drawn from the realm's own
records (``data/towns.json``), so a generated hook always lands
somewhere the codex has already walked to.

    python3 tools/winterfire_rumour.py                 # one rumour
    python3 tools/winterfire_rumour.py -n 3 --seed 412 # three rumours
    python3 tools/winterfire_rumour.py --quest         # a full quest hook
    python3 tools/winterfire_rumour.py --lamp          # a Veil lamp, named
    python3 tools/winterfire_rumour.py --crown         # a dead crown, described

Outputs are rumour, not fact (see codex/economy.md on the three
ledgers): mark anything worth keeping *Unresolved* and sign the record.
"""

import argparse
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_towns():
    try:
        with open(ROOT / "data" / "towns.json", encoding="utf-8") as fh:
            return json.load(fh)["towns"]
    except Exception:  # pragma: no cover - towns shipped with the repo
        return [{"name": "Alderhelm", "region": "Crownlands"}]


PEOPLE = [
    "a boatman of Marda Toll's who has stopped naming sandbars",
    "Kerrin of the Quays' boy with the black scale sewn to his sleeve",
    "a Hearthkeeper carrying winter coal who will not say which house asked",
    "a Warden home from the treeline who keeps listening for a bow that hums",
    "a tally-clerk who has started notching sticks twice, by accident, in fear",
    "a lampwright's apprentice at the Lamp Shore who counts the grey flame first",
    "a carter who drove the southern convoy and will not describe the ash-fires",
    "an Iron Brother between contracts, drinking to a name he is owed",
    "a dwarf delver's widow, named once at the winter fire, asking twice",
    "a pilgrim at Mirrormere who set down a lamp with someone else's name",
    "a Grey Market broker at Saltmere selling a silence by the ebb tide",
    "Barrow-Watcher Ansel's relief, nineteen years a watcher and counting",
]

TROUBLES = [
    "a lamp that burned grey without heat and drifted south against the current",
    "a bell ringing under a bridge, upstream, out of season",
    "a seam in the deep workings that has started answering in a man's voice",
    "a wight walking the King's Road in a dead knight's ring, calling a living name",
    "a ship that came in with sails set, hold dry, and no manifest at all",
    "a bow found snapped against a root, humming when the wind rises",
    "a lantern with spent oil that will not go out until it is set down",
    "a forge-fire burning three shades greyer since Fademoon",
    "coins left on a riverbank by the drowned, spent only at the Grey Market",
    "ash-fires standing in ranks where no camp is, south of the Last Gate",
    "a name written in a tally-book by a hand the clerk does not own",
    "a harpy singing in a loved voice on the Ashen road at dusk",
]

TWISTS = [
    "and everyone who saw it agrees on everything except what it means.",
    "and the Crown's official position is that the matter is 'entered'.",
    "and the tally-clerk has already priced it — half in iron, half in names.",
    "and the Nightscale will sell the *next* telling, but not this one.",
    "and the thing wants something. In Alderich, things usually want a name.",
    "and the Wardens have cut it into the Holt's bark, which means it is true there.",
    "and someone has already offered to pay for it — quietly, at the Hollow Quay.",
    "and the Sanctum calls it a mercy, the Circle calls it a working, and Maren calls it hers.",
]

PRICES = [
    "The price, when it is named, is a name spoken once at a winter fire.",
    "The price is a memory of home, given freely and never returned.",
    "The price is presence: be there when the first question is asked.",
    "The price is a silence owed forever. The Hand accepts nothing else.",
    "The price is one kind day, and the payer cannot recall which.",
    "The price is entered in the Rune of Aldur until it is paid. Until it is paid.",
]

LAMP_FIRST = ["Tobin", "Elowen", "Bram", "Serrick", "Mira", "Hesta", "Maren",
              "Ansel", "Dorna", "Petyr", "Aldric", "Wren", "Cassa", "Odo", "Fenna"]
LAMP_KEEPERS = ["a lampwright of the Lamp Shore", "a mother at Mirrormere",
                "a boatman of the Silverflow", "a Hearthkeeper of Ravensbridge",
                "a warden's kin at Thornhollow", "a fisher's widow at Silverford"]
LAMP_PRICES = ["the name is kept by the lake, and the dead learn the door behind it",
               "the flame leans south at dusk and will not be turned",
               "the clay is fired with ash from one hearth, and remembers warmth",
               "the wick was cut from a dead man's coat, and burns steady"]

CROWN_MATERIALS = ["a crown of grey bone", "a circlet of plain gold, worn thin",
                   "a crown of twisted iron from a deep seam",
                   "a circlet of burnt ash-wood and grey cloth",
                   "a crown cast to look like the Iron Crown, and isn't"]
CROWN_LORDS = ["the Crowned Lich of Velmora", "a dead lord who keeps his malice",
               "the wight in the dead knight's ring", "a grey wight wearing a last living voice",
               "the name the Embervein seam is learning to sing"]
CROWN_WANTS = ["the free houses' loyalty, bent to the grave",
               "the name of the one living soul who looked into its light",
               "a lantern that will not go out, set on its tower",
               "the three blank lines of the royal roll, filled in its own hand",
               "one name spoken at every winter fire in the kingdom — its own"]


def place(rng, towns):
    t = rng.choice(towns)
    return f"{t['name']} in the {t['region']}"


def rumour(rng, towns):
    return (f"They say at {place(rng, towns)}, {rng.choice(PEOPLE)} has seen "
            f"{rng.choice(TROUBLES)} — {rng.choice(TWISTS)}")


def quest(rng, towns):
    town = rng.choice([t for t in towns if t.get("population", 1) > 0] or towns)
    lines = [
        f"QUEST CHARGE — posted at {place(rng, towns)}",
        f"  The charge: {rng.choice(TROUBLES).capitalize()}, and it has been "
        f"entered in the tally at {town['name']}. Sworn heroes are asked to go.",
        f"  The trail: take the King's Road to {town['name']}; ask who keeps "
        f"the roll there, and read what is written before you read what is wished.",
        f"  The price: {rng.choice(PRICES)}",
        f"  The reward: pay in coin if the chest allows, in kind if it does not — "
        f"and your name entered in the roll, which in Alderich is the surer coin.",
        f"  Unresolved: {rng.choice(TWISTS)}",
    ]
    return "\n".join(lines)


def lamp(rng, towns):
    return (f"A Veil lamp for {rng.choice(LAMP_FIRST)} — fired by "
            f"{rng.choice(LAMP_KEEPERS)} for the setting-adrift at Mirrormere. "
            f"Its mark: {rng.choice(LAMP_PRICES)}.")


def crown(rng, towns):
    return (f"They describe {rng.choice(CROWN_MATERIALS)} said to be kept by "
            f"{rng.choice(CROWN_LORDS)} in the Mournlands, and it wants "
            f"{rng.choice(CROWN_WANTS)}.")


def main(argv=None):
    p = argparse.ArgumentParser(description="Winterfire rumours & hooks for Alderich.")
    p.add_argument("-n", type=int, default=1, help="how many to roll")
    p.add_argument("--seed", type=int, default=None, help="seed for a repeatable telling")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--quest", action="store_true", help="a full quest hook")
    mode.add_argument("--lamp", action="store_true", help="a named Veil lamp")
    mode.add_argument("--crown", action="store_true", help="a dead crown, described")
    args = p.parse_args(argv)
    rng = random.Random(args.seed)
    towns = load_towns()
    fn = quest if args.quest else lamp if args.lamp else crown if args.crown else rumour
    for _ in range(max(1, args.n)):
        print(fn(rng, towns))
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
