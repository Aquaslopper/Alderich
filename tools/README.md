# Tools of the Keeper

*Instruments for walking the kingdom, kept with the archive. They read the realm's structured records in [`data/`](../data) — change a figure there, and the tools change with it.*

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

The same reckoning, in your browser, lives in the **Crown & Council** wing of the [live Codex](../site/) — the tool is its terminal twin, with seasons and seeded events turned forward.

## Winterfire — [`winterfire_rumour.py`](winterfire_rumour.py)

```bash
python3 tools/winterfire_rumour.py                 # one tavern rumour
python3 tools/winterfire_rumour.py -n 3 --seed 412 # three, repeatable
python3 tools/winterfire_rumour.py --quest         # a full quest hook
python3 tools/winterfire_rumour.py --lamp          # a Veil lamp, named
python3 tools/winterfire_rumour.py --crown         # a dead crown, described
```

Places are drawn live from [`data/towns.json`](../data/towns.json); troubles, twists and prices are Alderich's own (grey lamps, singing seams, winterfire names, silences owed). Outputs are **rumour, not fact** — pin what you like to the board, mark the rest *Unresolved*, and sign the record if you keep any of it.

*— The Circle of the Spheres (keeper's instruments division)*
