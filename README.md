# ⚜ The Archive of Alderich

> *"Know the realm before you claim it."*
> — inscription above the gates of Alderhelm
> 
> Rival Kingdom: https://github.com/Aquaslopper/Erathor

---

## 📣 [AN OPEN LETTER FROM THE HALL OF THE SUN](OPEN-LETTER.md) — *Thawmoon 413*

> **To the free houses, Wardens, boatmen, smiths, lamp-keepers and watchers of Alderich — and to Erathor, across the western sea.** *No cipher. Sent west aboard the Grey Gull to be pinned beside your board at the Gull & Anchor.*

*"It was not an army that came across the western sea. It was a sentence."* Erathor knew our ink-hand watched its Lantern Road, and answered with intrusive wording — *"a name is spent, not borrowed,"* the Price Law, the Oath of the Lantern — planted in our counting-house and our posted charges. **Alderich follows the true gods; Erathor does not.** Under Aldur's Rune **no name is spent; every name entered stands bound until the debt is paid.** Justiciar Ysolde Mark and Tola Renwick struck the phrase from the Crown's tally, sealed [The Ward of the True Word](chronicles/the-ward-of-the-true-word.md), shut the Gullhaven moth-ledger channel as a conduit, and amended the Westward Lamps charge to bring back figures only. **Read the full open letter →** [OPEN-LETTER.md](OPEN-LETTER.md).

> **⚖ Seedmoon 413 — the answer came back, and it came inside our own rules.** The *Grey Gull* returned to the Hollow Quay with two packets: **figures for the tally, sentences for the seal**, and nothing dressed as law. The Ward was worked as a procedure for the first time, and [The Assay of the Two Tables](chronicles/the-assay-of-the-two-tables.md) is its working edge — foreign counts weighed twice and entered once, marked *agreed*, *unweighed* or *refused*; walking copies sealed and witnessed. Three copies have come home glossed in a hand no clerk will claim, writing **Aldur's** grammar, not theirs. Erathor keeps a weekly watch on this kingdom's chronicle; the Hall now keeps a register back — [`tools/far_shore_register.py`](tools/far_shore_register.py) — because a creditor's ledger is answered with a creditor's ledger. Received: [The Figures from Aurenhold](chronicles/the-figures-from-aurenhold.md). Filed: [The Fourth Dossier](Rival/the-fourth-dossier.md). Posted: [Quest Scroll: The Foot of the Stair](chronicles/quest-the-foot-of-the-stair.md).

> **⚜ Bloommoon 413 — the brotherhood was renewed, not installed.** Talk from the far shore, filed as attributed intelligence in [The Fifth Dossier](Rival/the-fifth-dossier.md), of a guarding guild to claim the sealed Core was answered at the Festival of Solvar by [The Brotherhood Renewed](chronicles/the-brotherhood-renewed.md): the oath sworn by the true gods and the Old Ones, the Charter sealed, the Roll opened by name, and a charge to carry the charter to the watches — [Quest Scroll: The Keeper's Seal](chronicles/quest-the-keepers-seal.md). The brotherhood roll that proves the memory seamless is [`tools/brotherhood_roll.py`](tools/brotherhood_roll.py).

> **🌿 Greenmoon 413 — the realm keeps its own hearth.** Alderich opens [The Greenmoon Hearth](chronicles/the-greenmoon-hearth.md): a Hearth Roll of the Lost for Elowen, Bram and Serrick, a witnessed Drawer Watch in the Spire, and a charge to carry the realm's own counts home — [Quest Scroll: The Hearth Roll](chronicles/quest-the-hearth-roll.md). The Thornwood debt remains bound and unpaid; remembrance is not pretended to be payment.

> **🌿 The Greenmoon Compact — a hearth-town and a keeper's roll.** Alderich seals [The Greenmoon Compact](chronicles/the-greenmoon-compact.md): the Hearth Roll of the Lost, the Drawer Watch, the Keepers of the Hearth Roll, **Hearthcross** and the **Roll of Nine Hearths**. The new [Hearth Roll volume](codex/hearth-roll.md) and [`data/hearth.json`](data/hearth.json) keep the names and counts; [The Hearthcross Charter](chronicles/the-hearthcross-charter.md) gives the sixteenth settlement five doors. Charges stand for [The Drawer Watch](chronicles/quest-the-drawer-watch.md) and [The Hearthcross Fair](chronicles/quest-the-hearthcross-fair.md), and [`tools/hearth_roll.py`](tools/hearth_roll.py) checks the keeping.

> **📰 Haymoon 413 — Alderich has its own news.** Sealed dossiers informed the Hall, but Erathor's tellings counted our grey lamps at Gullhaven while our own households heard only rumour — so the Council charters [The True Word Press](chronicles/the-true-word-press.md): broadsheets weighed twice and entered once, read aloud at seven news boards, copies sent west aboard the *Grey Gull*. Written to be read across the sea and quoted back: every foreign item attributed, marked and filed — Alderich answers by plain telling. [The First Broadsheet](chronicles/the-first-broadsheet.md) prints their hour-behind lamp *agreed*, their reported guarding-guild talk, no charter shown, *unweighed*, and their false gods *refused* — beside Maren's tally, the sealed third drawer, and the Thornwood debt still unpaid. [Quest Scroll: The Crier's Road](chronicles/quest-the-criers-road.md) carries it whole to the watches, and [`tools/true_word_press.py`](tools/true_word_press.py) proves every item attributed and marked.

---

**Alderich is not a setting described in this repository. This repository _is_ Alderich.**

Its files are the **Royal Codex**. Its history is the **Year 412 Record**. Its
issues are charges posted at the Hall of the Sun. Its pull requests are scrolls
carried to the Circle of the Spheres by travelling keepers. Every commit,
codex page, map, and chronicle adds a stone to the realm.

Welcome, traveler. Mind the grey wind, and never trust a lantern that has
gone out.

---

## 🌐 The archive is live

Open the **Codex of Alderich** in your browser at
**[aquaslopper.github.io/Alderich](https://aquaslopper.github.io/Alderich/)** —
served from this repo by GitHub Pages. The archive now stands as a small kingdom in itself, in seven wings:

- **The Gate** — Alderhelm at dawn, the realm's figures, and doors left ajar
- **The Codex** — thirteen searchable volumes (spells to ruins, press to hearth), filtered and read in full
- **The News** — the True Word Press's living broadsheet: every item attributed and marked *agreed*, *unweighed* or *refused*
- **The Atlas** — sixteen settlements pinned upon the painted map, by region
- **Crown & Council** — the seats of power, the laws that bite, and the interactive **Royal Ledger** on the sealed 412 tally
- **The Chronicle** — the Year 412 Record as a timeline, with every scroll of the archive linked
- **The Quest Board** — open charges on parchment, price always named

To walk it from within the repository, serve the root and enter at `/site/`:

```bash
python3 -m http.server 8000
```

The Codex links outward into the scrolls it displays, so the archive is served **whole**: the chronicles, the codex volumes, the sealed dossiers and the open letter stand on the water beside it. The ward that keeps those doors true is [`tools/ward_of_links.py`](tools/ward_of_links.py) — run it with `--check` before a turn, and `--artifact pages-dist` against a built one, because a link that opens on nothing is the one lie a kingdom of written law cannot tell.

---

## 🗺️ The shelves of the archive

| Door | What you will find |
| --- | --- |
| 📖 [`codex/`](https://github.com/Aquaslopper/Alderich/tree/main/codex) | The **Royal Codex** — history, geography, factions, the nine spheres, the pantheon, the bestiary, the heroes, the artifacts, the calendar, the **peoples**, the **ruins**, and the kingdom inside: economy, finance, military, politics |
| 📜 [`chronicles/`](https://github.com/Aquaslopper/Alderich/tree/main/chronicles) | The scrolls — decrees, legends, records, and open **quest charges**, from the Decree of Founding to the word from the far shore |
| 🗃️ [`data/`](https://github.com/Aquaslopper/Alderich/tree/main/data) | The realm as game-data — spells, monsters, artifacts, heroes, factions, towns (with five doors apiece), peoples, ruins, economy, military and government, kept as structured JSON |
| 🧮 [`tools/`](https://github.com/Aquaslopper/Alderich/tree/main/tools) | The keeper's instruments — the **Keeper's Tally** (three-ledger engine) and **Winterfire** rumours; read the realm's records live. See [`tools/README.md`](tools/README.md) |
| 🖼️ [`assets/`](https://github.com/Aquaslopper/Alderich/tree/main/assets) | The maps and portraiture — the kingdom map, the far-shore chart, the faces of the realm, and three new paintings: Alderhelm at dawn, the Council’s hands on the tree-and-crown table, and the Last Gate convoy. [`assets/web/`](https://github.com/Aquaslopper/Alderich/tree/main/assets/web) holds light copies for the browser; the full paintings stay here |
| 🌐 [`site/`](https://github.com/Aquaslopper/Alderich/tree/main/site) · [Live Codex](https://aquaslopper.github.io/Alderich/) | The Royal Archive in your browser — Gate, Codex, Atlas, Crown & Council, Chronicle, Quest Board, and the News, drawn live from the realm's records |
| ⚔️ [`AGENTS.md`](AGENTS.md) | The **Axeon Core** — the sealed law of the world, and the keeper's charge |

**New here? Take this path:**

1. Read [`chronicles/decree-of-founding.md`](chronicles/decree-of-founding.md) — the charter of the Crown, Year 1.
2. Read [`chronicles/the-mourning.md`](chronicles/the-mourning.md) — the fall of Velmora, sung at the Veil.
3. Read [`chronicles/the-three-of-the-grey-wind.md`](chronicles/the-three-of-the-grey-wind.md) — the three Wardens the grey wind took, and the debt Alderhelm has not answered.
4. Read [`chronicles/the-far-shore.md`](chronicles/the-far-shore.md) — the ship out of the west, and the kingdom whose lanterns are dying.
5. Open the [Codex](https://aquaslopper.github.io/Alderich/) and browse the Bestiary.
6. Glance at the [quest scrolls](chronicles/quest-the-iron-crown.md) and pick a charge of your own.

---

## 🔥 The present dread

The Year 412 of the Fourth Age is set down in full, and the realm is not at peace.

On the Veil, a grey wind out of the Mournlands crossed Thornwood's eastern
treeline and took three Wardens. One of forty-three lamps at Mirrormere burned
grey and drifted south against the current. The third Dark licence drawer in
the Spire of the Circle was found broken, and a leaf of the Tome of the First
Circle bears nine names — seven struck through, the last two those of Archmage
Vell and High Matron Elira.

In the south, the dead are mustering at Velmora beneath a grey crown of bone.
And on the last night of the year, a cog out of the western sea came into the
Hollow Quay bearing word of **Erathor**, a kingdom across the water whose
lanterns are dying one by one — and a far lantern that burns without oil.

No one agrees on what it means. That disagreement is the story.

And in Frostmoon 413 the kingdom inside the legend was finally written down: a Treasury solvent in grain with an empty coin chest, an army of charters and hired names, and a Council of Free Houses that voted the southern convoy and deferred everything else. The rumours above now have something underneath them that must pay for them, man them, and answer for them. See [Economy](codex/economy.md), [Finance](codex/finance.md), [Military](codex/military.md), and [Politics](codex/politics.md) — and try the **Royal Ledger** on the live Codex, which keeps the Year 412 tally and lets you test the choices the Council deferred.

In **Thawmoon 413** the King went to the Hollow Quay and put the deferred first question to the Far Lantern. The flame leant south, then west, then went white; the Hand's boy answered *"A name"* into his cipher, and Tola Renwick entered *a name called in, not given* for the Crown. That night the Sea-Lords' Towers lit west-facing, the ash-fires at Velmora turned west, and an answer went out from Alderhelm — a count, not an army ([The First Question](chronicles/the-first-question.md), [The Western Watch](chronicles/the-western-watch.md)). Across the sea, [The Third Dossier](Rival/the-third-dossier.md) keeps watch on Erathor's Spring High Assize: Duke Cassian's vacancy petition stands adjourned, Therion's spoken name is expiring, the sixty-first lamp has fallen an hour behind its lighter, and the sixty-second lamp on the stair going down and west remains unbuilt while Gullhaven opens its own tally of our grey flames. **Erathor knows our ink-hand watched it, and follows false gods:** [The Ward of the True Word](chronicles/the-ward-of-the-true-word.md) seals the border of the kingdom's language against their doctrine — no name is spent in Alderich; every name entered stands bound until the debt is paid.

---

## 🏛️ How this repo _lives_ as a world

| GitHub thing | In Alderich |
| --- | --- |
| **Commits** | Entries in the [Year 412 Record](codex/history.md) — dated, signed, permanent |
| **Issues** | Charges posted at the [Hall of the Sun](chronicles/quest-the-iron-crown.md) |
| **Pull requests** | Scrolls delivered to the Circle (see [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`.github/pull_request_template.md`](https://github.com/Aquaslopper/Alderich/blob/main/.github/pull_request_template.md)) |
| **Releases / tags** | A new **Age** begins: `v1.0` _The Founding of the Archive_, and so on |
| **Contributors** | Scribes of the Circle — every hand that adds a scroll, and the record keeps its name |
| **Branches** | Roads not yet taken — _what if_ the Crown marched south? |
| **The file tree** | The kingdom itself: every province, guild, relic, and tale in its place |

A file is not finished when it is written. A town gains a new keeper when a
chronicle needs one. A relic is only *cataloged* once someone has paid its
price. The world grows the way a real chronicle grows: unevenly, by many
hands, with rumours that contradict each other.

---

## ✍️ Add to the archive

You do not need the Crown's permission. Read [`AGENTS.md`](AGENTS.md) — the
**Axeon Core**, the sealed law of the world — and
[`CONTRIBUTING.md`](CONTRIBUTING.md) for the short version: put the right
scroll in the right drawer, bind it to canon, leave a door ajar, and sign the
record.

Beginners: the [quest scrolls](chronicles/quest-the-iron-crown.md) are gentle
first charges — *invent a tavern rumour*, *name a sandbar on the Silverflow* —
that take five minutes and last forever.

---

## 🗺️ The future of Alderich _(roads not yet built)_

Ideas waiting for a scribe, a cartographer, or a builder:

- **A full Atlas** — the [Codex](https://aquaslopper.github.io/Alderich/) grows
  into a browsable realm with every chronicle, quest, and road
- **Interactive fiction** — a playable text adventure set in Alderhelm in the
  Year 412, built from these files
- **A classic-style RPG ruleset** — classes, spheres, and dungeon-crawling in
  the spirit of the old west-coast computer epics
- **Generators** — a tavern-rumour generator, a lantern-name generator, a
  dead-crown generator for game-masters
- **An anthology** — many voices, one realm: every contributor a traveller with
  a tale to tell by lamplight
- **The far shore** — the road between Alderich and Erathor, and the answer the
  *Grey Gull* is still waiting for

The Crown is not yet Iron. The map is unfinished. The lanterns are going out.

_Come and help us keep them lit._

— _The Circle of the Spheres, Alderhelm, 412th Year of the Fourth Age_
