# Tools of the Keeper

*Instruments for walking the kingdom, kept with the archive. They read the realm's structured records in [`data/`](https://github.com/Aquaslopper/Alderich/tree/main/data) — change a figure there, and the tools change with it.*

## The Keeper's Tally — [`tally_ledger.py`](tally_ledger.py)

Alderich runs on three ledgers at once (coin, kind, and the name-price — see [`codex/economy.md`](../codex/economy.md)). This engine keeps all three, where a single-currency model would miss the kingdom's actual crisis: solvent in grain, empty in coin.

```bash
python3 tools/tally_ledger.py                  # dashboard at Frostmoon 413
python3 tools/tally_ledger.py budget           # the sealed year, by fiscal quarter
python3 tools/tally_ledger.py budget --quarter Hay-Gold
python3 tools/tally_ledger.py prices --region Thornwood --quarter Fade-Bone
python3 tools/tally_ledger.py trade Crownlands # goods, routes & fairs of a region
python3 tools/tally_ledger.py muster           # the eleven forces, with costs
python3 tools/tally_ledger.py simulate 24 --seed 412   # turn two years of moons
```

Fiscal quarters follow the Alderic moons (Seed–Bloom sowing, Hay–Gold harvest, Fade–Bone the Veil and deep watch, Still–Frost tally and winter), with the income/expenditure shares set down in [`codex/finance.md`](../codex/finance.md). The simulation tracks the coin chest, the grain barns, and name-debts carried in the Rune — and when the chest would go negative it sells grain, then takes a tally loan, and says aloud which creditor it chose. `--write PATH` saves the run as JSON.

The same reckoning, in your browser, lives in the **Crown & Council** wing of the [live Codex](https://aquaslopper.github.io/Alderich/site/) — the tool is its terminal twin, with seasons and seeded events turned forward.

## Winterfire — [`winterfire_rumour.py`](winterfire_rumour.py)

```bash
python3 tools/winterfire_rumour.py                 # one tavern rumour
python3 tools/winterfire_rumour.py -n 3 --seed 412 # three, repeatable
python3 tools/winterfire_rumour.py --quest         # a full quest hook
python3 tools/winterfire_rumour.py --lamp          # a Veil lamp, named
python3 tools/winterfire_rumour.py --crown         # a dead crown, described
```

Places are drawn live from [`data/towns.json`](../data/towns.json); troubles, twists and prices are Alderich's own (grey lamps, singing seams, winterfire names, silences owed). Outputs are **rumour, not fact** — pin what you like to the board, mark the rest *Unresolved*, and sign the record if you keep any of it.

## The Hollow Quay Register — [`far_shore_register.py`](far_shore_register.py)

The far shore keeps a weekly watch on this kingdom's chronicle. A creditor's ledger is answered with a creditor's ledger: this register holds the head of Erathor's record that Alderich last answered, in [`far_shore_register.json`](far_shore_register.json), and says whether an answer is owed. It reads only what the rival publishes — a local clone if a keeper has one, otherwise their public record — and it is rung weekly by [`.github/workflows/far-shore-register.yml`](https://github.com/Aquaslopper/Alderich/blob/main/.github/workflows/far-shore-register.yml).

```bash
python3 tools/far_shore_register.py                    # who is owed, and since when
python3 tools/far_shore_register.py --check            # exit 1 when Erathor has turned
python3 tools/far_shore_register.py --local ../Erathor # from a clone, listing their new commits
python3 tools/far_shore_register.py --update --answered chronicles/the-figures-from-aurenhold.md
python3 tools/far_shore_register.py --ward --strict    # audit the border of the kingdom's language
```

`--ward` is the second instrument and the one the Justiciar asked for. [The Ward of the True Word](../chronicles/the-ward-of-the-true-word.md) forbids a sentence of Erathor's from standing in binding record unattributed, so the register walks `chronicles/`, `codex/`, `site/` and the root scrolls, lists every line carrying a false-god phrase, and marks whether the line or the leaves about it attribute the speech. `Rival/` is sealed intelligence and exempt by name; `AGENTS.md` is the Core and stands untouched. The audit reports and a keeper decides — with `--strict` it fails a build, which is how the Ward stops being a sentiment.

## The Greenmoon Hearth Roll — [`hearth_roll.py`](hearth_roll.py)

The Greenmoon Compact joins the Hearth Roll of the Lost, the Drawer Watch, the Keepers of the Hearth Roll, Hearthcross and the Roll of Nine Hearths. This instrument proves that those keepings stand in both the human-readable Codex and the structured record: the three names, the two new offices, the new settlement, the civic faction, the relic and every new chronicle. It does not decide whether the Crown has paid its debt; it proves that the keeping was entered in every drawer that must carry it.

```bash
python3 tools/hearth_roll.py                 # report the keeping
python3 tools/hearth_roll.py --check         # exit 1 on a gap
```

The state in [`hearth_roll.json`](hearth_roll.json) names what must be present. A keeper runs `--check` before a turn; [`.github/workflows/ward.yml`](https://github.com/Aquaslopper/Alderich/blob/main/.github/workflows/ward.yml) runs it with the other wards.

## The True Word Press — [`true_word_press.py`](true_word_press.py)

Alderich's own news, chartered in Haymoon 413: broadsheets weighed twice and entered once, read aloud at seven news boards, written for a hostile reader across the sea. This instrument proves that the Press stands in both the human-readable Codex and the structured record — the charter, the Keeper of the Press, the faction, the eight marked items of the First Broadsheet, and the four founding scrolls — and that every broadsheet item from beyond the sea carries its Assay mark and its attribution. It also holds the name discipline of Article VII: the rival's nickname for the Press, filed once attributed in the founding record, must never stand in a masthead, a site banner, the front-door record, or the westbound sheet itself. It does not decide what the news should say; it proves the item was attributed and marked before it was pinned.

```bash
python3 tools/true_word_press.py                 # report the keeping
python3 tools/true_word_press.py --check         # exit 1 on a gap
```

The state in [`true_word_press.json`](true_word_press.json) names what must be present. A keeper runs `--check` before a turn; [`.github/workflows/ward.yml`](https://github.com/Aquaslopper/Alderich/blob/main/.github/workflows/ward.yml) runs it with the other wards.

## The Ward of Links — [`ward_of_links.py`](ward_of_links.py)

*What is written holds* — and a link that opens on nothing is the opposite of that. The living Codex links outward into the scrolls it displays, so a door can be true in the repository and broken on the water for want of a folder in the Pages artifact. This ward walks every door in `site/` and in every scroll, twice: against the shelves as kept, and against a built artifact as a traveller actually opens it.

```bash
python3 tools/ward_of_links.py                       # report what it found
python3 tools/ward_of_links.py --check               # exit 1 on a door that opens on nothing
python3 tools/ward_of_links.py --artifact pages-dist  # audit the deployed tree
```

A folder counts as a door only when a leaf stands in it, because Pages lists no shelves. When the ward finds a broken door, mend the link or ship the folder — and remember that a new wing in the site needs its folder in [`.github/workflows/pages.yml`](https://github.com/Aquaslopper/Alderich/blob/main/.github/workflows/pages.yml) as well as its links.

## The Brotherhood Roll — [`brotherhood_roll.py`](brotherhood_roll.py)

The brotherhood oath binds the keepers of this realm to keep the Core, keep the memory seamless, and keep Alderich to the true gods alone. Talk from the far shore of a guarding guild to claim the sealed Core, filed as attributed intelligence in [The Fifth Dossier](../Rival/the-fifth-dossier.md), must answer to that record: who keeps it, by what oath, and since when. This roll walks the record and says whether the answer stands.

```bash
python3 tools/brotherhood_roll.py                 # report the standing
python3 tools/brotherhood_roll.py --check         # exit 1 on a gap in the seamless memory
```

It checks that the sealed scroll's oath names the true gods and the Old Ones, that the Codex and the structured record both carry the Brotherhood of the Sealed Core with the same sigil, that every chronicle stands in the Codex index, that the renewal, the charge and the fifth dossier stand on the shelves that must carry them, and that no binding shelf claims a guarding guild unattributed. The roll reports; a keeper mends the drawer or signs the record.

*— The Circle of the Spheres (keeper's instruments division)*
