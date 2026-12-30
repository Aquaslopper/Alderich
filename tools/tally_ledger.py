#!/usr/bin/env python3
"""The Keeper's Tally — Alderich's three-ledger engine.

A working model of the kingdom's money, musters and seasons, built on
the same figures sealed in ``codex/finance.md`` and kept as structured
record in ``data/economy.json`` (``treasury412``), ``data/military.json``
and ``data/towns.json``. Unlike a single-currency ledger, Alderich runs
on three ledgers at once — **coin**, **kind** (grain, iron, salt), and
the **name-price** (debts entered in rolls and the Rune of Aldur) — and
this tool keeps all three. Change a figure in ``data/``, and every
output here changes with it. (What is written holds.)

    python3 tools/tally_ledger.py                  # dashboard, Frostmoon 413
    python3 tools/tally_ledger.py budget           # the year, by fiscal quarter
    python3 tools/tally_ledger.py budget --quarter "Hay-Gold"
    python3 tools/tally_ledger.py prices           # commodity prices by region
    python3 tools/tally_ledger.py prices --region Thornwood
    python3 tools/tally_ledger.py trade Crownlands # a region's goods & markets
    python3 tools/tally_ledger.py muster           # the forces, with costs
    python3 tools/tally_ledger.py simulate 24 --seed 412

Money: 1 Crown = 20 shillings = 240 pennies. The ironmark is a weight
of Embervein iron (about 30 pennies at the Highcrag weighing), not a
coin. Tool outputs are a keeper's reckoning, not new canon: the sealed
412 tally in finance.md remains fact.
"""

import argparse
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

MOONS = ["Frostmoon", "Thawmoon", "Seedmoon", "Bloommoon", "Greenmoon",
         "Haymoon", "Goldmoon", "Fruitmoon", "Fademoon", "Duskmoon",
         "Bone-moon", "Stillmoon"]

# Fiscal quarters of the Alderic year (see codex/finance.md, "Seasonal
# shape"). Shares are of the year's *coin* — grain rent arrives in kind
# at Goldmoon, tolls flow in the sailing months, and the winter watches
# are dearest exactly when income is lowest.
QUARTERS = {
    "Seed-Bloom":  {"moons": ["Seedmoon", "Bloommoon", "Greenmoon"],
                    "income": 0.15, "expense": 0.22,
                    "note": "Sowing. Levy musters after Seedmoon; tolls thin; salt dear."},
    "Hay-Gold":    {"moons": ["Haymoon", "Goldmoon", "Fruitmoon"],
                    "income": 0.45, "expense": 0.20,
                    "note": "Harvest. Grain rent in kind, Harvest Fair at Ravensbridge, chest at its fullest."},
    "Fade-Bone":   {"moons": ["Fademoon", "Duskmoon", "Bone-moon"],
                    "income": 0.18, "expense": 0.30,
                    "note": "The Veil and deep watch. Southern roads empty; Anvil Gate hires dearest Iron Brothers."},
    "Still-Frost": {"moons": ["Stillmoon", "Frostmoon", "Thawmoon"],
                    "income": 0.22, "expense": 0.28,
                    "note": "Tally and winter. Oaths renewed, tally-sticks cut, debts called or rolled."},
}
QUARTER_ORDER = list(QUARTERS)


def load_json(name):
    with open(DATA / name, encoding="utf-8") as fh:
        return json.load(fh)


def treasury():
    return load_json("economy.json")["treasury412"]


def fmt(cr):
    """Render Crowns the tally-room way, with pennies alongside."""
    cr = float(cr)
    sign = "-" if cr < 0 else ""
    pennies = round(abs(cr) * 240)
    crowns, rem = divmod(pennies, 240)
    shillings, p = divmod(rem, 12)
    parts = []
    if crowns:
        parts.append(f"{crowns:,} Crown" + ("" if crowns == 1 else "s"))
    if shillings:
        parts.append(f"{shillings} shilling" + ("" if shillings == 1 else "s"))
    if p or not parts:
        parts.append(f"{p} penn" + ("y" if p == 1 else "ies") if parts else "0 Crowns")
    return sign + " + ".join(parts)


def quarter_of(moon):
    for q, spec in QUARTERS.items():
        if moon in spec["moons"]:
            return q
    return None


def grey_surcharge(year, line_name):
    """Keeper's forecast surcharge (not canon): after 412, if the south
    is unresolved, only the southern/northern watch bills grow — the
    Barrowgate watch, the Anvil Gate, and winter stores — by 3% a year.
    A treasurer shows a council exactly this, grimly."""
    watched = ("Barrowgate", "Anvil Gate", "Winter watch")
    if year > 412 and any(w in line_name for w in watched):
        return 1.0 + 0.03 * (year - 412)
    return 1.0


def budget_rows(quarter=None, year=412):
    """(income rows, expense rows) in Crowns for one quarter or the year."""
    t = treasury()
    q_in = QUARTERS[quarter]["income"] if quarter else 1.0
    q_out = QUARTERS[quarter]["expense"] if quarter else 1.0
    coin_share = t["incomeCoinRealised"] / t["incomeValued"]
    income = []
    for line in t["incomeLines"]:
        valued = line["crowns"] * q_in * grey_surcharge(year, line["item"]) if False else line["crowns"] * q_in
        coin = valued * coin_share if line["form"] != "mostly kind" else valued * 0.18
        income.append((line["item"], valued, coin))
    expenses = []
    for line in t["expenditureLines"]:
        valued = line["crowns"] * q_out * grey_surcharge(year, line["item"])
        expenses.append((line["item"], valued))
    return income, expenses


def print_budget(quarter=None, year=412):
    t = treasury()
    income, expenses = budget_rows(quarter, year)
    head = f"{quarter} · {year}" if quarter else f"The full year · {year}"
    print(f"\nTHE TALLY — {head}")
    print("=" * len(head) + "======")
    if quarter:
        print(f"  {QUARTERS[quarter]['note']}")
    print(f"\n  {'INCOME (valued)':<58} {'valued':>10}  {'in coin':>10}")
    tot_v = tot_c = 0.0
    for name, valued, coin in income:
        tot_v += valued; tot_c += coin
        print(f"  {name[:58]:<58} {valued:>10,.0f}  {coin:>10,.0f}")
    print(f"  {'TOTAL INCOME':<58} {tot_v:>10,.0f}  {tot_c:>10,.0f}")
    print("\n  " + "EXPENDITURE".ljust(58) + f"{'valued':>10}")
    tot_e = 0.0
    for name, valued in expenses:
        tot_e += valued
        print(f"  {name[:58]:<58} {valued:>10,.0f}")
    print(f"  {'TOTAL EXPENDITURE':<58} {tot_e:>10,.0f}")
    print(f"\n  Nominal balance (valued): {fmt(tot_v - tot_e)}")
    # Coin chest motion: opening chest only applies to the sealed year.
    if year == 412 and not quarter:
        print(f"  Coin chest: opening {fmt(t['openingCoinChest'])} + coin in {fmt(t['incomeCoinRealised'])}"
              f" − coin out {fmt(t['expenditureCoin'])} = {fmt(t['closingCoinChest'])} (after tally loans)")
        for loan in t["tallyLoans"]:
            print(f"    loan: {loan['lender']:<52} +{loan['amount']:,} Cr")
        for arr in t["arrears"]:
            print(f"    ARREARS: {arr['owedTo']} — {fmt(arr['amount'])} ({arr['status']})")


def economy():
    return load_json("economy.json")


def print_prices(region=None, quarter=None):
    eco = economy()
    qmult = 1.0
    if quarter:
        # Crude keeper's seasonality: grain and salt swing hardest.
        qmult = {"Seed-Bloom": 1.25, "Hay-Gold": 0.8, "Fade-Bone": 1.35, "Still-Frost": 1.15}[quarter]
    print(f"\nPRICES{' — ' + region if region else ''}{' — ' + quarter if quarter else ''} (pennies)")
    print("-" * 72)
    for c in eco["commodities"]:
        if region and c["region"].lower() != region.lower():
            continue
        p = c.get("pricePennies", 0)
        if c.get("valuePennies"):
            p = c["valuePennies"]
        shown = "priced by the question" if p == 0 else f"{round(p * qmult):,}p per {c['unit']}"
        print(f"  {c['name']:<42} {c['region']:<18} {shown}")
    if quarter:
        print(f"\n  (seasonal adjustment ×{qmult} applied; at Goldmoon grain falls, in Bone-moon coal doubles.)")


def print_trade(region):
    eco = economy()
    print(f"\nTRADE — {region}")
    print("-" * 72)
    goods = [c for c in eco["commodities"] if c["region"].lower() == region.lower()]
    if not goods:
        print(f"  No commodities recorded for '{region}'. Regions: " +
              ", ".join(sorted({c['region'] for c in eco['commodities']})))
        return
    for c in goods:
        price = c.get("pricePennies") or c.get("valuePennies") or 0
        print(f"  OUT  {c['name']:<40} — {c['producer']}")
        print(f"       route: {c['route']}  ({price}p)" if price else f"       route: {c['route']}")
    for m in eco.get("markets", []):
        if m["region"].lower() == region.lower():
            print(f"  FAIR {m['name']:<40} — {m['season']}; toll: {m['toll']}")


# Estimated annual coin cost by unit id, from finance.md expenditure
# lines. Kind and name-price portions are noted, never hidden.
UNIT_COST = {
    "hall-spears": ("in coin, with keep", None),
    "alderhelm-watch": ("3,200 Cr coin (watch, gates & bells line)", 3200),
    "barrowgate-watch": ("5,600 Cr coin + 1,900 Cr grain/salt in kind", 5600),
    "anvil-gate-garrison": ("shares 9,600 Cr valued with the Iron Brothers", 4800),
    "iron-brotherhood": ("4,800 Cr coin + 4,800 Cr iron + the names", 4800),
    "stormreach-sea-watch": ("3,900 Cr coin (sea-watch towers line)", 3900),
    "circle-battle-mages": ("grant 2,700 Cr out; licence fees 2,350 Cr in", -350),
}


def print_muster():
    mil = load_json("military.json")
    print("\nTHE MUSTER — forces of the realm (Stillmoon 412 strengths)")
    print("-" * 78)
    for u in mil["units"]:
        cost, _ = UNIT_COST.get(u["id"], ("by charter, toll-share or house feeding", None))
        print(f"  {u['name']:<28} {u['strength']}")
        print(f"  {'':<28} {u['station']} — under {u['commander']}")
        print(f"  {'':<28} paid: {cost}")
    print("\n  Note: most of these forces are not the King's to order. See codex/military.md.")


EVENTS = [
    ("The seam sings louder below Highcrag. Thane Borin seals another level; iron dearer.",
     {"expense": 900, "kind": -400}),
    ("A grey wind crosses the treeline. Extra watches at the Eastern Ford; barges held at Silverford.",
     {"expense": 700}),
    ("The Sunken Bell rings out of season, upstream. The river closes a night; tolls lost, no light shown.",
     {"income": -600}),
    ("A western cog makes Stormhaven with a manifest at last. Customs — if custody is ruled.",
     {"income": 1200}),
    ("Hobgoblins under grey cloth test the Anvil Gate. Dreya's contract is extended a month.",
     {"expense": 1100}),
    ("Goldmoon fair breaks the stallage record at Ravensbridge. The barns fill; the chest breathes.",
     {"kind": 1500, "moon": "Goldmoon"}),
    ("The dead at Velmora turn west in the night. Barrowgate doubles its watch; Ansel sends for riders.",
     {"expense": 600}),
    ("Kerrin's boy calls at the tally-room door with silver — and a renewed price, unnamed.",
     {"loan": 2000, "namedebt": 1}),
    ("Maren settles the grey lamp's tally at the Lamp Shore: one flame counted, southbound.",
     {"namedebt": 1}),
    ("Harvest fails light in the east. The grain reserve is opened early; prices climb.",
     {"kind": -1200, "expense": 500}),
]


def simulate(moons=24, seed=412, write_path=None):
    t = treasury()
    rng = random.Random(seed)
    chest = float(t["closingCoinChest"])          # 0 at Frostmoon 413
    barns = float(t["incomeValued"] - t["expenditureValued"])  # nominal surplus, held in kind
    name_debt = 1                                  # Thornwood, bound in the Rune
    loans = []
    log = []
    print(f"\nSIMULATION — {moons} moons from Frostmoon 413 (seed {seed})")
    print("Three ledgers kept: coin chest · grain barns (Cr valued) · name-debts carried.")
    print("-" * 78)
    for i in range(moons):
        moon = MOONS[i % 12]
        year = 413 + i // 12
        q = quarter_of(moon) or "Still-Frost"
        spec = QUARTERS[q]
        coin_in = t["incomeCoinRealised"] * spec["income"] / 3
        coin_out = t["expenditureCoin"] * spec["expense"] / 3
        kind_in = t["incomeInKind"] * spec["income"] / 3
        kind_out = t["expenditureInKindSupplied"] * spec["expense"] / 3
        chest += coin_in - coin_out
        barns += kind_in - kind_out
        notes = []
        if rng.random() < 0.45:
            pool = [e for e in EVENTS if e[1].get("moon", moon) == moon]
            text, fx = pool[rng.randrange(len(pool))]
            coin_in += fx.get("income", 0) * (spec["income"] * 3)
            coin_out += fx.get("expense", 0) * (spec["expense"] * 3)
            chest += fx.get("income", 0) - fx.get("expense", 0)
            barns += fx.get("kind", 0)
            name_debt += fx.get("namedebt", 0)
            if fx.get("loan"):
                chest += fx["loan"]
                loans.append(f"{moon} {year}: +{fx['loan']:,} Cr counting-house silver (price unnamed)")
            notes.append(text)
        if chest < -2500 and barns > 0:
            sold = min(barns / 2, -chest)
            barns -= sold; chest += sold
            notes.append(f"Barns opened: {sold:,.0f} Cr of grain sold into the fair (prices sag).")
        if chest < 0:
            need = -chest
            lender = "Embervein bond rolled" if len(loans) % 2 == 0 else "Nightscale silver taken"
            chest = 0
            loans.append(f"{moon} {year}: {lender} +{need:,.0f} Cr")
            if "Nightscale" in lender:
                name_debt += 1
            notes.append(f"Tally loan: +{need:,.0f} Cr ({lender}). The chest is zero again; the debt is not.")
        line = (f"  {moon:<10} {year}  chest {chest:>9,.0f} Cr · barns {barns:>9,.0f} Cr · "
                f"name-debts {name_debt}")
        print(line)
        for n in notes:
            print(f"             ↳ {n}")
        log.append({"moon": moon, "year": year, "chest": round(chest), "barns": round(barns),
                    "nameDebts": name_debt, "notes": notes})
    print("-" * 78)
    print(f"  End state: chest {chest:,.0f} Cr · barns {barns:,.0f} Cr valued · name-debts carried: {name_debt}")
    print(f"  Tally loans taken: {len(loans)}")
    for l in loans:
        print(f"    {l}")
    if name_debt > 3:
        print("  The clerks' finding: the kingdom is being carried by its creditors —")
        print("  the clans, the Hand, and the dead. Pay a name-debt this year, Keeper.")
    state = {"seed": seed, "moons": moons, "chest": round(chest), "barns": round(barns),
             "nameDebts": name_debt, "loans": loans, "log": log}
    if write_path:
        Path(write_path).write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        print(f"  Written: {write_path}")
    return state


def print_dashboard():
    t = treasury()
    print("\n⚜ THE KEEPER'S TALLY — Alderich, Frostmoon 413")
    print("=" * 52)
    print(f"  Sealed 412 income (valued)   {t['incomeValued']:>12,} Cr   (coin {t['incomeCoinRealised']:,})")
    print(f"  Sealed 412 expenditure       {t['expenditureValued']:>12,} Cr   (coin {t['expenditureCoin']:,})")
    print(f"  Nominal surplus (in barns)   {t['incomeValued'] - t['expenditureValued']:>12,} Cr")
    print(f"  Coin chest, Stillmoon close  {t['closingCoinChest']:>12,} Cr")
    for loan in t["tallyLoans"]:
        print(f"  Owed: {loan['lender'][:44]:<44} {loan['amount']:>8,} Cr")
    for arr in t["arrears"]:
        print(f"  ARREARS: {arr['owedTo'][:40]:<40} {arr['amount']:>8,} Cr — UNPAID")
    print("\n  Commands: budget · prices · trade <region> · muster · simulate [moons]")


def main(argv=None):
    p = argparse.ArgumentParser(description="The Keeper's Tally — Alderich's three-ledger engine.")
    sub = p.add_subparsers(dest="cmd")
    b = sub.add_parser("budget", help="income & expenditure by fiscal quarter")
    b.add_argument("--quarter", choices=QUARTER_ORDER, default=None)
    b.add_argument("--year", type=int, default=412)
    pr = sub.add_parser("prices", help="commodity prices by region")
    pr.add_argument("--region", default=None)
    pr.add_argument("--quarter", choices=QUARTER_ORDER, default=None)
    tr = sub.add_parser("trade", help="a region's goods, routes and fairs")
    tr.add_argument("region")
    sub.add_parser("muster", help="the forces of the realm, with costs")
    s = sub.add_parser("simulate", help="turn the moons and watch the three ledgers")
    s.add_argument("moons", type=int, nargs="?", default=24)
    s.add_argument("--seed", type=int, default=412)
    s.add_argument("--write", metavar="PATH", default=None)
    args = p.parse_args(argv)
    if args.cmd == "budget":
        print_budget(args.quarter, args.year)
    elif args.cmd == "prices":
        print_prices(args.region, args.quarter)
    elif args.cmd == "trade":
        print_trade(args.region)
    elif args.cmd == "muster":
        print_muster()
    elif args.cmd == "simulate":
        simulate(args.moons, args.seed, args.write)
    else:
        print_dashboard()
    return 0


if __name__ == "__main__":
    sys.exit(main())
