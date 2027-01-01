// The Codex of Alderich — a build-free royal archive that reads /data/*.json
// Wings: Gate (home) · Codex · Atlas · Crown & Council · Chronicle · Quest Board · News (True Word Press)
const SOURCE = "../data";

const DATASETS = {
  spells:    { label: "Spells",    file: "spells.json",    title: "Spells of the Nine Spheres",   icon: "✦", filter: "sphere",
               blurb: "Nine spheres, nine prices. Every working is paid for in flesh or memory — mana is only the counter the masters write in their ledgers." },
  monsters:  { label: "Bestiary",  file: "monsters.json",  title: "The Bestiary",                 icon: "☽", filter: "category",
               blurb: "Beasts of field and forest, the goblinkin, the walking dead of the Mournlands, and things older than the Crown. Threats are catalogued, not exaggerated." },
  artifacts: { label: "Artifacts", file: "artifacts.json", title: "Artifacts of Power",           icon: "⚷", filter: "tier",
               blurb: "Relics catalogued by tier — Lesser, Greater, Legendary. Every one of them wants something; the curse column is where the truth lives." },
  hearth:    { label: "Hearth Roll", file: "hearth.json", title: "The Hearth Roll of the Lost",   icon: "🕯", filter: "type",
               blurb: "The Greenmoon keeping — the three names, the Drawer Watch, the Keepers of the Hearth Roll, Hearthcross and the Roll of Nine Hearths." },
  press:     { label: "True Word Press", file: "press.json", title: "The True Word Press — Alderich's Own News", icon: "📰", filter: "type",
               blurb: "The Haymoon keeping — the Press Charter, the First Broadsheet's eight marked items, the seven news boards and the Keeper of the Press. Every far-shore item attributed and marked agreed, unweighed or refused." },
  heroes:    { label: "Heroes",    file: "heroes.json",    title: "Heroes of the Realm",          icon: "⚔", filter: "sphere",
               blurb: "The old vocations and the later callings — knights, paladins, witch-hunters, mariners, runescribes. Each class is bound to a sphere and an oath." },
  factions:  { label: "Factions",  file: "factions.json",  title: "Factions & Houses",            icon: "⚑", filter: "type",
               blurb: "The great houses, orders and guilds that bind Alderich together — and pull it apart. The Crown is only the first among them." },
  economy:   { label: "Economy",   file: "economy.json",   title: "Prices, Markets & Wages",      icon: "⚖", filter: "region",
               blurb: "Fourteen commodities, seven markets, seven wages — and the name-price that no coin table can hold. Income and expenditure live in Finance." },
  military:  { label: "Military",  file: "military.json",  title: "The Military of Alderich",     icon: "♜", filter: "region",
               blurb: "Eleven forces held together by charter and contract: who holds each gate, what they are paid, and who they actually answer to." },
  government:{ label: "Offices",   file: "government.json",title: "Offices & Seats of Power",     icon: "♛", filter: null,
               blurb: "Seventeen seats of power — who can say yes, and who can say no. Includes the Keeper of the Tally, the Justiciar of the Rune, the Keeper of the Press, and the Hand that holds no office at all." },
  towns:     { label: "Towns",     file: "towns.json",     title: "Settlements of Alderich",      icon: "⌂", filter: "region",
               blurb: "Sixteen settlements of the named realm — 108,020 souls in the towns of record, every town with its five doors: inn, market, faith, defence. Open the Atlas to see them pinned upon the painted map." },
  peoples:   { label: "Peoples",   file: "peoples.json",   title: "The Peoples of Alderich",      icon: "♟", filter: "region",
               blurb: "Eight peoples by hearth, charter and custom — free houses, embervein clans, wardens, boatmen, lamp-shore folk, and the dead of the Mournlands, who remain a constituency." },
  ruins:     { label: "Ruins",     file: "ruins.json",     title: "Ruins & Endangered Places",    icon: "☠", filter: "region",
               blurb: "Seven endangered places rated in crowns of bone, with their defences, lawful entry, and the true price of going in. The price column is where the truth lives." },
};

const LIST_KEY = {
  spells: "spells", monsters: "monsters", artifacts: "artifacts", hearth: "entries", press: "entries",
  heroes: "classes", factions: "factions", towns: "towns",
  economy: "commodities", military: "units", government: "offices",
  peoples: "peoples", ruins: "ruins",
};
const NAME_KEY = {
  spells: "name", monsters: "name", artifacts: "name", hearth: "name", press: "name",
  heroes: "class", factions: "name", towns: "name",
  economy: "name", military: "name", government: "name",
  peoples: "name", ruins: "name",
};

const TIMELINE = [
  { moon: "The Founding · Year 1", title: "Aldric the Unifier gathers the houses", dread: false,
    text: "The Decree of Founding binds the broken houses under one banner, charters the Circle and the Sanctum, and swears the House Alderich to serve the realm before itself. The Iron Crown raised for that day is already a thing the realm is waiting for.",
    href: "../chronicles/decree-of-founding.md", link: "The Decree of Founding" },
  { moon: "Fademoon 412 · The Veil", title: "The grey wind crosses Thornwood’s treeline", dread: true,
    text: "Elowen, Bram and Serrick are lost holding the eastern treeline. Cassa cuts their names into the Holt’s bark and petitions Alderhelm for a debt of three lives. No answer has come.",
    href: "../chronicles/the-three-of-the-grey-wind.md", link: "The Three of the Grey Wind" },
  { moon: "Fademoon 412 · The Veil", title: "Forty-three lamps; one burns grey", dread: true,
    text: "At Mirrormere one of the forty-three Veil lamps burns grey without heat and drifts against the current toward the southern shore. Maren the Lampwright refuses High Matron Elira’s order to surrender it.",
    href: "../chronicles/the-lamps-of-the-veil.md", link: "The Lamps of the Veil" },
  { moon: "Duskmoon 412", title: "A crewless ship; a broken seal", dread: true,
    text: "A ship with set sails and no living soul comes into the Hollow Quay bearing a black scale and a warning: “Mirrormere — do not gaze.” In the Spire, the third Dark licence drawer is found broken, a leaf beneath it bearing nine names.",
    href: "../chronicles/the-black-scale-pact.md", link: "The Black Scale Pact" },
  { moon: "Bone-moon 412 · Night of Nox", title: "The Anvil Gate holds — at a price in names", dread: false,
    text: "Captain Dreya’s forty Iron Brothers hold Ironhold’s gate while hobgoblins muster below under a grey crown of bone. The contract: half in iron, half in names spoken at the winter fire. The Embervein’s lower seal still holds, singing.",
    href: "../chronicles/the-anvil-gate-muster.md", link: "The Anvil Gate Muster" },
  { moon: "Stillmoon 412", title: "Oaths renewed; a ship out of the west", dread: false,
    text: "King Aldric IV renews the oath in a plain gold circlet; three Thornwood lines stand blank. On the last night of the year the Grey Gull brings word of Erathor — and a lantern that burns without oil, now in the Nightscale counting-house.",
    href: "../chronicles/the-far-shore.md", link: "The Far Shore" },
  { moon: "Stillmoon 412 · Last Day", title: "The tally is sealed: chest at zero", dread: true,
    text: "Keeper of the Tally Tola Renwick closes the year solvent on paper by 10,200 Crowns — held in grain barns — with the coin chest at zero, the Embervein bond rolled, Nightscale silver taken, and Thornwood’s 1,800 Crowns bound in the Rune but unpaid.",
    href: "../chronicles/the-tally-of-stillmoon.md", link: "The Tally of Stillmoon" },
  { moon: "Frostmoon 413 · Day of Crowning", title: "The Council sits; the convoy rolls south", dread: false,
    text: "The Council of Free Houses answers four questions by voting one: a grain, salt and iron convoy to Barrowgate and Ironhold, paid from the barns. The debt, the seam and the lantern are deferred. New tally-sticks are cut.",
    href: "../chronicles/the-council-of-free-houses.md", link: "The Council of Free Houses" },
  { moon: "Frostmoon 413", title: "Sixty-one lamps; a lamp entered as owed", dread: true,
    text: "Word returns from Erathor: Brenna Marlow keeps sixty-one lamps on a spoken royal name, and the temple book enters a lamp as owed. At Mirrormere, Maren begins the weekly lamp tally of grey flames.",
    href: "../chronicles/the-lamp-ledgers.md", link: "The Lamp Ledgers" },
  { moon: "Thawmoon 413", title: "The first question is asked at the Hollow Quay", dread: false,
    text: "The King asks the Far Lantern what it wants. The flame leans south, then west, then goes white; the Hand speaks “A name” into its cipher, and Tola Renwick refuses the west's spent-name doctrine: under Aldur no name is spent, every name entered stands bound until paid. No second question is asked.",
    href: "../chronicles/the-first-question.md", link: "The First Question" },
  { moon: "Thawmoon 413", title: "An answer goes out from Alderhelm: a count, not an army", dread: true,
    text: "The Sea-Lords' Towers light west-facing; the ash-fires at Velmora turn west as the dead pass without approaching the Last Gate; grey-crown hobgoblins return with twice-weighed Embervein iron. A weekly western watch and a charge across the sea are posted.",
    href: "../chronicles/the-western-watch.md", link: "The Western Watch" },
  { moon: "Thawmoon 413", title: "The Ward of the True Word", dread: false,
    text: "Erathor follows false gods and knows our ink-hand watched it. Justiciar Ysolde Mark strikes their spent-name doctrine from the Crown's tally: no name is spent in Alderich; every name entered stands bound until the debt is paid. The Gullhaven moth-ledger channel is shut.",
    href: "../chronicles/the-ward-of-the-true-word.md", link: "The Ward of the True Word" },
  { moon: "Thawmoon 413", title: "An Open Letter to both shores", dread: false,
    text: "The Hall of the Sun publishes what Erathor planted and what Alderich did to counter it, nailing the letter to the gates and sending a copy west aboard the Grey Gull for the board at the Gull & Anchor. No cipher — let both shores read the same words.",
    href: "../OPEN-LETTER.md", link: "An Open Letter from the Hall of the Sun" },
  { moon: "Seedmoon 413", title: "The answer comes back in two packets", dread: false,
    text: "The Grey Gull returns on the first spring tide with figures for the tally and sentences for the seal — Erathor answering inside the Ward. Read aloud before the Justiciar and the Keeper of the Tally, struck once, and entered with this shore's weighing attached. The bearer who refused the Hand's silver is named in the royal roll; the lamp owed west is entered here also.",
    href: "../chronicles/the-figures-from-aurenhold.md", link: "The Figures from Aurenhold" },
  { moon: "Seedmoon 413", title: "The assay: weighed twice, entered once", dread: true,
    text: "On Dorn’s iron-weight the Hall rules how a foreign figure may be believed, and every walking copy is numbered, sealed and witnessed. Three copies have come home glossed in a hand no clerk will claim — behind unbroken seals, in Alderic script, saying entered, not spent.",
    href: "../chronicles/the-assay-of-the-two-tables.md", link: "The Assay of the Two Tables" },
  { moon: "Seedmoon 413", title: "A charge to the foot of the stair", dread: false,
    text: "The first charge to leave the realm carrying the Ward as its own clause: walk the far shore’s Lantern Road to the Barrow’s mouth, set a lamp of Alderich at the head of the stair going down and west, and count what stands there already.",
    href: "../chronicles/quest-the-foot-of-the-stair.md", link: "Quest Scroll: The Foot of the Stair" },
  { moon: "Bloommoon 413 · Festival of Solvar", title: "The brotherhood renewed, not installed", dread: false,
    text: "Talk from the far shore of a guarding guild to claim the sealed Core, filed as attributed intelligence and entered unweighed, is answered at the Festival of Solvar by a renewal in the open: the oath sworn by the true gods and the Old Ones, the Charter sealed, the Roll opened by name, and Justiciar Ysolde Mark chosen First Keeper for the year.",
    href: "../chronicles/the-brotherhood-renewed.md", link: "The Brotherhood Renewed" },
  { moon: "Bloommoon 413", title: "A charge to carry the charter home", dread: false,
    text: "Carry the sealed Charter of the Brotherhood to the Warden’s Holt, the Lamp Shore, the Last Gate and the Hollow Quay, let each keeping enter it, and bring it home sealed as it left — weighed twice, entered once, and entered, not erased, if it is written in.",
    href: "../chronicles/quest-the-keepers-seal.md", link: "Quest Scroll: The Keeper’s Seal" },
  { moon: "Greenmoon 413", title: "The realm keeps its own hearth", dread: false,
    text: "The Council of Free Houses opens a Hearth Roll of the Lost for Elowen, Bram and Serrick, and a Drawer Watch with Vell and Elira. The Thornwood debt remains bound and unpaid; remembrance is not pretended to be payment.",
    href: "../chronicles/the-greenmoon-hearth.md", link: "The Greenmoon Hearth" },
  { moon: "Greenmoon 413", title: "A charge to the realm’s own keepings", dread: false,
    text: "Carry the Hearth Roll to the Warden’s Holt, the Lamp Shore, the Last Gate and the Hearth of Hesta. Bring back the realm’s own counts, sealed as they left and witnessed at both ends.",
    href: "../chronicles/quest-the-hearth-roll.md", link: "Quest Scroll: The Hearth Roll" },
  { moon: "Greenmoon 413", title: "The Greenmoon Compact is sealed", dread: false,
    text: "Five articles join the Hearth Roll, the Drawer Watch, the Keepers of the Hearth Roll, Hearthcross and the Roll of Nine Hearths. The Thornwood debt remains bound and unpaid.",
    href: "../chronicles/the-greenmoon-compact.md", link: "The Greenmoon Compact" },
  { moon: "Greenmoon 413", title: "The Drawer Watch keeps the count", dread: true,
    text: "Vell and Elira put two keepers at every opening of the Spire's licence drawers. The third seal remains broken and the nine-name leaf remains unclaimed; the watch enters what it finds without erasing it.",
    href: "../chronicles/the-drawer-watch.md", link: "The Drawer Watch" },
  { moon: "Greenmoon 413", title: "Hearthcross is chartered", dread: false,
    text: "A new hearth-town on the King's Road receives five doors, the Compact Stone and a first Greenmoon Fair. The realm's structured record now holds sixteen settlements and 108,020 souls.",
    href: "../chronicles/the-hearthcross-charter.md", link: "The Hearthcross Charter" },
  { moon: "Haymoon 413 · Lighting of the Forge", title: "Alderich has its own news", dread: false,
    text: "Sealed papers informed the Hall but not the realm, so the Council charters the True Word Press: broadsheets weighed twice and entered once, read aloud at seven boards, written for a hostile reader across the sea who will quote them back.",
    href: "../chronicles/the-true-word-press.md", link: "The True Word Press" },
  { moon: "Haymoon 413", title: "The First Broadsheet is pinned", dread: true,
    text: "Issue the First tells the gates Erathor's attributed record — their hour-behind lamp agreed, their charterless guarding-guild talk unweighed, their false gods refused — beside Maren's tally, the sealed third drawer and the Thornwood debt still unpaid.",
    href: "../chronicles/the-first-broadsheet.md", link: "The First Broadsheet" },
  { moon: "Haymoon 413", title: "A charge to carry the news whole", dread: false,
    text: "Carry the First Broadsheet to the Holt, the Lamp Shore, the Last Gate, the Anvil Gate and Hearthcross, read it whole at each board, and bring the witness-roll home sealed as it left.",
    href: "../chronicles/quest-the-criers-road.md", link: "Quest Scroll: The Crier’s Road" },
];

const SCROLLS = [
  ["the-true-word-press.md", "The True Word Press", "Haymoon 413", "Alderich founds its own news, because sealed papers do not inform a realm; Kerrin of the Quays is Keeper of the Press."],
  ["the-press-charter.md", "The Press Charter", "Haymoon 413", "Seven articles: news entered not rumoured, true gods in the masthead, charges told plain and filed, no name spent, copies read aloud, our own debts in the same ink, every item written for a hostile reader."],
  ["the-first-broadsheet.md", "The First Broadsheet", "Haymoon 413", "Issue the First — Erathor's record told plain and marked, beside Maren's tally, the sealed drawer and the unpaid Thornwood debt."],
  ["quest-the-criers-road.md", "Quest Scroll: The Crier’s Road", "Haymoon 413", "Carry the First Broadsheet whole to the Holt, the Lamp Shore, the Last Gate, the Anvil Gate and Hearthcross."],
  ["the-greenmoon-compact.md", "The Greenmoon Compact", "Greenmoon 413", "Five articles join the Hearth Roll, the Drawer Watch, the Keepers, Hearthcross and the Roll of Nine Hearths."],
  ["the-drawer-watch.md", "The Drawer Watch", "Greenmoon 413", "Two keepers at every opening; the third drawer stays sealed and the nine-name leaf is entered as found."],
  ["the-hearthcross-charter.md", "The Hearthcross Charter", "Greenmoon 413", "The sixteenth settlement is chartered with five doors and a first Greenmoon Fair."],
  ["quest-the-drawer-watch.md", "Quest Scroll: The Drawer Watch", "Greenmoon 413", "Count and witness the three drawers. Do not open the third or strike a name."],
  ["quest-the-hearthcross-fair.md", "Quest Scroll: The Hearthcross Fair", "Greenmoon 413", "Carry the Compact to Hearthcross and bring back the first fair's count of beds, stalls and hearths."],
  ["the-greenmoon-hearth.md", "The Greenmoon Hearth", "Greenmoon 413", "The Council opens a Hearth Roll of the Lost and a Drawer Watch, keeping Alderich's own debts in view."],
  ["quest-the-hearth-roll.md", "Quest Scroll: The Hearth Roll", "Greenmoon 413", "Carry the Hearth Roll to the Holt, the Lamp Shore, the Last Gate and the Hearth of Hesta. Bring the counts home sealed."],
  ["the-brotherhood-renewed.md", "The Brotherhood Renewed", "Bloommoon 413", "At the Festival of Solvar the brotherhood oath is renewed in the open; the Charter is sealed and the Roll opened by name."],
  ["quest-the-keepers-seal.md", "Quest Scroll: The Keeper’s Seal", "Bloommoon 413", "Carry the sealed charter to the Holt, the Lamp Shore, the Last Gate and the Hollow Quay. Bring it home sealed."],
  ["the-figures-from-aurenhold.md", "The Figures from Aurenhold", "Seedmoon 413", "Erathor's answer comes east in two packets: figures for the tally, sentences for the seal."],
  ["the-assay-of-the-two-tables.md", "The Assay of the Two Tables", "Seedmoon 413", "Foreign counts weighed twice and entered once — and three sealed copies come home glossed."],
  ["quest-the-foot-of-the-stair.md", "Quest Scroll: The Foot of the Stair", "Seedmoon 413", "Carry a lamp of Alderich to the head of the stair going down and west. Count; bind no name to a wick."],
  ["the-ward-of-the-true-word.md", "The Ward of the True Word", "Thawmoon 413", "False-god wording is struck from the tally; no name is spent in Alderich."],
  ["the-first-question.md", "The First Question", "Thawmoon 413", "The King asks the Far Lantern what it wants; the answer is spoken twice."],
  ["the-western-watch.md", "The Western Watch", "Thawmoon 413", "Ash-fires turn west; twice-weighed iron below the Anvil Gate; the beacons light."],
  ["quest-the-westward-lamps.md", "Quest Scroll: The Westward Lamps", "Thawmoon 413", "Carry the Crown’s count across the Grey Weed Meridian. Do not speak a royal name."],
  ["the-lamp-ledgers.md", "The Lamp Ledgers", "Frostmoon 413", "Sixty-one lamps up their mountain road; a lamp entered as owed; Maren’s tally begins."],
  ["the-tally-of-stillmoon.md", "The Tally of Stillmoon", "Stillmoon 412", "Tola Renwick seals the year’s account: solvent in grain, empty in coin."],
  ["the-council-of-free-houses.md", "The Council of Free Houses", "Frostmoon 413", "Four questions, one vote — the southern convoy."],
  ["the-southern-muster.md", "The Southern Muster", "Frostmoon 413", "Dorn’s convoy record to Barrowgate and the Anvil Gate."],
  ["quest-the-southern-convoy.md", "Quest Scroll: The Southern Convoy", "Frostmoon 413", "Escort the winter convoy. Paid in kind — and in names."],
  ["the-account-of-avran.md", "The Account of Avran", "Stillmoon 412", "The Erathorian envoy’s own account of his kingdom and its Dimming."],
  ["the-counting-house.md", "The Counting-House", "Stillmoon 412", "Kerrin’s second record; the Hand names its price for the first question."],
  ["the-far-shore.md", "The Far Shore", "Stillmoon 412", "A ship out of the western sea brings word of Erathor."],
  ["the-barrow-watch.md", "The Barrow-Watch", "Stillmoon 412", "Ansel’s roll: ash-fires in ranks, and the dead turned west."],
  ["the-oath-of-stillmoon.md", "The Renewing of Oaths", "Stillmoon 412", "Three blank lines for Thornwood in the royal roll."],
  ["the-hearthfire.md", "The Hearthfire", "Winter 412", "Bess records the rite — and the year the stone took no memory."],
  ["the-cartographers-oath.md", "The Cartographer’s Oath", "Year 412", "Idris Vale; the far-shore charter awaited."],
  ["the-sunken-bell.md", "The Sunken Bell", "Year 412", "Marda Toll: the river keeps its own roll."],
  ["the-embervein-price.md", "The Embervein Price", "Bone-moon 412", "Borin Stonehand: the seam has found a voice."],
  ["the-anvil-gate-muster.md", "The Anvil Gate Muster", "Bone-moon 412", "Dreya’s forty hold the gate under a grey crown."],
  ["the-black-scale-pact.md", "The Black Scale Pact", "Duskmoon 412", "A crewless ship, a black scale, a warning."],
  ["the-seal-of-nine.md", "The Seal of Nine", "Duskmoon 412", "Vell teaches the tithe; the third drawer stands broken."],
  ["the-lamps-of-the-veil.md", "The Lamps of the Veil", "Fademoon 412", "Maren’s record of the grey lamp of Tobin."],
  ["the-three-of-the-grey-wind.md", "The Three of the Grey Wind", "Fademoon 412", "Elowen, Bram, Serrick — and an unanswered debt."],
  ["quest-the-lantern-of-mira.md", "Quest Scroll: The Lantern of Mira", "Year 412", "Carry Bram’s burning lantern to Mira’s shrine. Not to Alderhelm."],
  ["quest-the-snapped-bow.md", "Quest Scroll: The Snapped Bow", "Year 412", "Elowen’s bow hums when the grey wind blows. Do not answer it."],
  ["quest-the-iron-crown.md", "Quest Scroll: The Iron Crown", "Year 412", "Recover the Crown before the Crowned Lich is crowned."],
  ["the-thornwood-vow.md", "The Thornwood Vow", "Undated", "“The land is the law, and we are its hands.” — Cassa"],
  ["the-mourning.md", "The Mourning", "Sung at the Veil", "The fall of Velmora, as the south remembers it."],
  ["decree-of-founding.md", "The Decree of Founding", "Year 1", "Aldric the Unifier’s charter of the Fourth Age."],
];

const QUESTS = [
  { posted: "Hall of the Sun · Year 412", title: "The Iron Crown",
    charge: "The Iron Crown of Alderich, lost since the Lich Wars, must be recovered from the Mournstone Vault in ruined Velmora before the Crowned Lich sets it on a dead brow — for then the free houses’ loyalty bends to the grave.",
    price: "Do not touch the Mournstone. Leave it sealed, or the land dies with it. The Still Lake shows fate, not mercy — and the Nightscale warns: do not gaze.",
    href: "../chronicles/quest-the-iron-crown.md" },
  { posted: "Warden’s Holt · Year 412", title: "The Lantern of Mira",
    charge: "Bram the Tracker’s lantern still burns in the grass north of Thornwood, oil spent, flame not. Carry it to Mira’s shrine at Mirrormere. Do not take it to Alderhelm.",
    price: "Whoever bears it is accompanied by one of the dead, unseen but not unheard — and it shows the dead as they were in life. They will know who looked.",
    href: "../chronicles/quest-the-lantern-of-mira.md" },
  { posted: "Thornwatch & Thornhollow · Year 412", title: "The Snapped Bow",
    charge: "Elowen’s bow, found snapped at the eastern treeline with grey cloth bound about the horn, will not be kept in Thornhollow. Carry it to the Holt, that the wood may judge it.",
    price: "Do not draw it. If it hums on the road, do not answer it. The bearer is followed by a wind that smells of the Mournlands.",
    href: "../chronicles/quest-the-snapped-bow.md" },
  { posted: "Hall of the Sun · Frostmoon 413", title: "The Southern Convoy",
    charge: "Escort grain, salt, oil and Embervein iron from Ravensbridge to Barrowgate and Ironhold, and see it entered wagon by wagon in Ansel’s watch-roll and Dorn’s forge ledger before the roads close.",
    price: "The chest stands at zero, so you will be paid in kind — and, if the road asks it, a name. The tally records everything. That is its mercy and its threat.",
    href: "../chronicles/quest-the-southern-convoy.md" },
  { posted: "Hall of the Sun · Thawmoon 413", title: "The Westward Lamps",
    charge: "Carry the tally of the first question and Maren’s grey-flame count west across the Grey Weed Meridian to Gullhaven. Read the moth-ledgers’ dark-street count and the board of our grey flames, and learn whether a sixty-second lamp has been built below the stair down and west.",
    price: "Paid in kind from the Ravensbridge barns, plus 400 Crowns of Nightscale silver in escrow — take the silver and the Hand will ask for your answer spoken twice. By the Ward of the True Word, bring back figures only: no western doctrine in your oath or ledger. Do not speak a name of Erathor’s blood royal on that shore, and do not gaze into Mirrormere on your return.",
    href: "../chronicles/quest-the-westward-lamps.md" },
  { posted: "Hall of the Sun · Seedmoon 413", title: "The Foot of the Stair",
    charge: "Go west on the first cog out of the Hollow Quay, walk the far shore’s Lantern Road to the Barrow’s mouth, and count the stair that goes down and west: its steps, its air, its water, and whose lamps already stand on it. Set a lamp of Alderich at the head of it. Bring back a Fenling clay tree-and-crown whole, if you can carry it honestly.",
    price: "Paid in kind out of the Ravensbridge barns, a line entered in the Rune of Aldur, and — for one who comes back — a name spoken at the hearth-fire. The 400 Crowns of Nightscale silver still stands in escrow, unclaimed by the last bearer: take it and the Hand will ask your answer twice. Speak no royal name, spend nothing, and bring back figures: the Ward travels with you.",
    href: "../chronicles/quest-the-foot-of-the-stair.md" },
  { posted: "Hall of the Sun · Bloommoon 413", title: "The Keeper’s Seal",
    charge: "Carry the sealed Charter of the Brotherhood of the Sealed Core to the Warden’s Holt, the Lamp Shore, the Last Gate and the Hollow Quay. Let each keeping enter it with its count, and bring the copy home sealed as it left, with every hand that held it named.",
    price: "Paid in kind out of the Ravensbridge barns, a line entered in the Rune of Aldur, and — for one who returns with the seal whole — a brother’s name spoken at the Festival of Solvar or the hearth-fire of Hesta. Speak no royal name, spend nothing, and bring back figures: the Ward and the Charter travel with you.",
    href: "../chronicles/quest-the-keepers-seal.md" },
  { posted: "Hall of the Sun · Greenmoon 413", title: "The Hearth Roll",
    charge: "Carry the Hearth Roll of the Lost to the Warden’s Holt, the Lamp Shore, the Last Gate and the Hearth of Hesta. Let each keeping enter its count, and bring the roll home sealed as it left, with every hand that held it named.",
    price: "Paid in kind out of the Ravensbridge barns, a line entered in the Rune of Aldur, and — for one who returns with the roll whole — a name spoken at the hearth-fire of Hesta. Speak no royal name, spend nothing, and bring back figures: what is found written is entered, not erased.",
    href: "../chronicles/quest-the-hearth-roll.md" },
  { posted: "Spire of the Circle · Greenmoon 413", title: "The Drawer Watch",
    charge: "Go to the Spire with two keepers, count the three licence drawers, witness their seals, and transcribe the nine-name leaf exactly as you find it. Do not open the third drawer and do not strike a name.",
    price: "Paid in kind from the Ravensbridge barns, a line entered in the Rune of Aldur, and a name spoken at the hearth-fire of Hesta for one who returns with the count whole. The Hall will not pay for an opening it did not witness.",
    href: "../chronicles/quest-the-drawer-watch.md" },
  { posted: "Hall of the Sun · Greenmoon 413", title: "The Hearthcross Fair",
    charge: "Carry the sealed Greenmoon Compact and the first supplies to Hearthcross. Help the Hearthkeepers open the Greenmoon Fair, and bring back the count of beds, stalls and hearths.",
    price: "Paid in kind from the Ravensbridge barns, a line entered in the Rune of Aldur, and a name spoken at the hearth-fire of Hesta for one who returns with the fair's count whole. Speak no royal name and spend nothing.",
    href: "../chronicles/quest-the-hearthcross-fair.md" },
  { posted: "Hall of the Sun · Haymoon 413", title: "The Crier’s Road",
    charge: "Carry the First Broadsheet whole to the Warden's Holt, the Lamp Shore, the Last Gate, the Anvil Gate and Hearthcross. Read it aloud at each board, pin the copies, and bring back the witness-roll sealed as it left, with any found line entered not erased.",
    price: "Paid in kind out of the Ravensbridge barns, a line entered in the Rune of Aldur, and — for one who returns with the roll whole — a name spoken at the hearth-fire of Hesta. Read whole or not at all; spend nothing; the shut harbour channel stays shut.",
    href: "../chronicles/quest-the-criers-road.md" },
];

let cache = {};          // dataset -> array
let spellNames = {};     // id -> name
let current = null;      // active dataset key (or "__search__")
let currentFilter = "All";
let searchHits = [];     // last global-search hits [{key, it}]
let searchQuery = "";

const $ = id => document.getElementById(id);
const nav = $("nav"), results = $("results"), searchInput = $("search");

/* ---------- Wing navigation ---------- */
function switchView(name) {
  ["home", "codex", "atlas", "crown", "chronicle", "quests", "news"].forEach(v => {
    $("view-" + v).classList.toggle("hidden", v !== name);
  });
  document.querySelectorAll("#wings button").forEach(b => b.classList.toggle("active", b.dataset.view === name));
  if (name !== "codex") document.querySelectorAll("#nav button").forEach(b => b.classList.remove("active"));
  window.scrollTo(0, 0);
}
document.addEventListener("click", e => {
  const v = e.target.closest("[data-view]");
  if (v) { switchView(v.dataset.view); return; }
  const o = e.target.closest("[data-open]");
  if (o && DATASETS[o.dataset.open]) { openDataset(o.dataset.open); }
});

/* ---------- Sidebar volumes ---------- */
Object.entries(DATASETS).forEach(([key, d]) => {
  const b = document.createElement("button");
  b.dataset.key = key;
  b.dataset.volume = key;
  b.innerHTML = `<span class="vol-icon">${d.icon}</span><span>${d.label}</span><span class="vol-count" data-count="${key}">…</span>`;
  b.onclick = () => openDataset(key);
  nav.appendChild(b);
});

async function load(key) {
  if (cache[key]) return cache[key];
  const res = await fetch(`${SOURCE}/${DATASETS[key].file}`);
  if (!res.ok) throw new Error(`Could not load ${DATASETS[key].file} (${res.status})`);
  const json = await res.json();
  const list = json[LIST_KEY[key]] || [];
  cache[key] = list;
  if (key === "spells") spellNames = Object.fromEntries(list.map(s => [s.id, s.name]));
  const badge = document.querySelector(`[data-count="${key}"]`);
  if (badge) badge.textContent = list.length;
  return list;
}

/* ---------- Codex browsing ---------- */
async function openDataset(key) {
  current = key; currentFilter = "All"; searchHits = [];
  switchView("codex");
  document.querySelectorAll("#nav button").forEach(b => b.classList.toggle("active", b.dataset.key === key));
  $("browse-eyebrow").textContent = "The Royal Codex · Volume";
  $("browse-title").textContent = DATASETS[key].title;
  $("browse-blurb").textContent = DATASETS[key].blurb;
  searchInput.value = "";
  results.innerHTML = "<p class='hint'>Summoning the records…</p>";
  try {
    const list = await load(key);
    buildChips(key, list);
    renderList(list, "");
  } catch (e) {
    results.innerHTML = `<p class='err'>${e.message}. Serve the repo from its root (python3 -m http.server 8000) so /data resolves.</p>`;
  }
}

function buildChips(key, list) {
  const wrap = $("filter-chips");
  const field = DATASETS[key].filter;
  wrap.innerHTML = "";
  if (!field) return;
  const values = ["All", ...new Set(list.map(i => i[field]).filter(Boolean))];
  values.forEach(val => {
    const c = document.createElement("button");
    c.className = "chip" + (val === "All" ? " active" : "");
    c.textContent = val;
    c.onclick = () => {
      currentFilter = val;
      wrap.querySelectorAll(".chip").forEach(x => x.classList.toggle("active", x === c));
      renderList(cache[key], searchInput.value);
    };
    wrap.appendChild(c);
  });
}

function tagFor(key, it) {
  if (key === "artifacts") return `<span class="tag badge b-${it.tier}">${it.tier}</span>`;
  if (key === "monsters") return `<span class="tag">${it.category}</span>`;
  if (key === "heroes") return `<span class="tag">${it.sphere} sphere</span>`;
  if (key === "factions") return `<span class="tag">${it.alignment}</span>`;
  if (key === "economy") return `<span class="tag">${it.region} · ${it.pricePennies > 0 ? it.pricePennies + "p " + it.unit : "priced by the question"}</span>`;
  if (key === "military") return `<span class="tag">${it.region} · ${it.type || ""}</span>`;
  if (key === "government") return `<span class="tag">${it.seat}</span>`;
  if (key === "towns") return `<span class="tag">${it.region} · ${it.type}</span>`;
  if (key === "peoples") return `<span class="tag">${it.region}</span>`;
  if (key === "ruins") return `<span class="tag badge b-Legendary">${it.threatLabel}</span>`;
  if (key === "spells") return `<span class="tag">${it.sphere} · Tier ${it.tier}</span>`;
  if (key === "press") return `<span class="tag">${it.status}</span>`;
  return "";
}

function cardFor(key, it, opts = {}) {
  const card = document.createElement("div");
  card.className = "card";
  const name = it[NAME_KEY[key]];
  const desc = it.description || it.authority || "";
  card.innerHTML = `<span class="seal">${DATASETS[key].icon}</span><h3>${name}</h3>${tagFor(key, it)}<p>${desc}</p>` +
    (opts.src ? `<span class="src">${DATASETS[key].label}</span>` : "");
  card.onclick = () => openDetail(key, it, opts.back);
  return card;
}

function renderList(list, q) {
  const key = current;
  const field = DATASETS[key] && DATASETS[key].filter;
  const ql = q.trim().toLowerCase();
  const items = list.filter(it => {
    if (field && currentFilter !== "All" && it[field] !== currentFilter) return false;
    const nm = (it[NAME_KEY[key]] || "").toLowerCase();
    return !ql || nm.includes(ql) || JSON.stringify(it).toLowerCase().includes(ql);
  });
  $("filter-chips").style.display = "";
  if (!items.length) { results.innerHTML = "<p class='hint'>No entries match. The clerks find nothing — which is also a finding.</p>"; return; }
  results.innerHTML = "";
  const back = () => renderList(cache[key], searchInput.value);
  items.forEach(it => results.appendChild(cardFor(key, it, { back })));
}

function openDetail(key, it, backFn) {
  current = key;
  document.querySelectorAll("#nav button").forEach(b => b.classList.toggle("active", b.dataset.key === key));
  switchView("codex");
  const name = it[NAME_KEY[key]];
  const rows = [];
  const add = (k, v) => { if (v !== undefined && v !== null && v !== "") rows.push([k, v]); };
  if (key === "spells") {
    add("Sphere", it.sphere); add("Tier", it.tier); add("Mana", it.mana);
    add("Effect", it.effect); add("Lore", it.description);
  } else if (key === "monsters") {
    add("Category", it.category); add("Hit Dice", it.hd); add("Armor Class", it.ac);
    add("Speed", it.speed + " ft"); add("Resistances", (it.resistances || []).join(", ") || "—");
    add("Loot", (it.loot || []).join(", ") || "—"); add("Lore", it.description);
  } else if (key === "artifacts") {
    add("Tier", `<span class="badge b-${it.tier}">${it.tier}</span>`);
    add("Type", it.type); add("Power", it.power);
    if (it.curse) add("Curse", it.curse);
    add("Lore", it.description);
  } else if (key === "hearth" || key === "press") {
    add("Type", it.type); add("Keeper", it.keeper); add("Status", it.status);
    add("Charge", it.charge); add("Lore", it.description);
  } else if (key === "heroes") {
    add("Sphere", it.sphere); add("Oath", it.oath);
    add("Starting Spells", (it.startingSpells || []).map(id => spellNames[id] || id).join(", "));
    add("Lore", it.description);
  } else if (key === "factions") {
    add("Type", it.type); add("Alignment", it.alignment); add("Sigil", it.sigil);
    add("Leader", it.leader); add("Lore", it.description);
  } else if (key === "towns") {
    add("Region", it.region); add("Type", it.type); add("Population", it.population.toLocaleString());
    add("Notable", (it.notable || []).join(", ") || "—");
    if (it.services) {
      add("Inn", it.services.inn); add("Market", it.services.market);
      add("Faith", it.services.faith); add("Defence", it.services.defence);
    }
    add("Lore", it.description);
  } else if (key === "peoples") {
    add("Region", it.region); add("Homeland", it.homeland); add("Leader", it.leader);
    add("Custom", it.custom); add("Saying", it.saying); add("Lore", it.description);
  } else if (key === "ruins") {
    add("Region", it.region); add("Threat", `<span class="badge b-Legendary">${it.threatLabel}</span>`);
    add("Defended by", it.defence); add("Lawful entry", it.access);
    add("Price of entry", it.price); add("Lore", it.description);
  } else if (key === "economy") {
    add("Region", it.region); add("Producer", it.producer); add("Unit", it.unit);
    add("Price", it.pricePennies > 0 ? it.pricePennies + " pennies" : "priced by the question, not the pound");
    add("Trade route", it.route); add("Lore", it.description);
  } else if (key === "military") {
    add("Type", it.type); add("Region", it.region); add("Station", it.station);
    add("Strength", it.strength); add("Commander", it.commander);
    add("Obligation", it.obligation); add("Contract", it.contract); add("Lore", it.description);
  } else if (key === "government") {
    add("Office", it.office); add("Holder", it.holder); add("Seat", it.seat);
    add("Authority", it.authority); add("Lore", it.description);
  }
  const dl = rows.map(([k, v]) => `<dt>${k}</dt><dd>${v}</dd>`).join("");
  const detail = document.createElement("div");
  detail.className = "detail";
  detail.innerHTML = `<p class="eyebrow">${DATASETS[key].label}</p><h3>${name}</h3><dl>${dl}</dl>
    <button class="back">&larr; Back to the volume</button>`;
  detail.querySelector(".back").onclick = () => backFn ? backFn() : openDataset(key);
  results.innerHTML = "";
  $("browse-title").textContent = DATASETS[key].title;
  $("browse-blurb").textContent = DATASETS[key].blurb;
  $("filter-chips").innerHTML = "";
  results.appendChild(detail);
  results.scrollIntoView({ behavior: "smooth", block: "start" });
}

searchInput.addEventListener("input", () => {
  if (current === "__search__") { runGlobalSearch(searchQuery); return; }
  if (current && cache[current]) renderList(cache[current], searchInput.value);
});

/* ---------- Global search across every volume ---------- */
let searchTimer = null;
const globalInput = $("global-search");
globalInput.addEventListener("input", () => {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(() => runGlobalSearch(globalInput.value), 220);
});
$("global-search-form").addEventListener("submit", e => { e.preventDefault(); runGlobalSearch(globalInput.value); });

async function runGlobalSearch(q) {
  q = (q || "").trim();
  searchQuery = q;
  if (!q) return;
  const ql = q.toLowerCase();
  await Promise.all(Object.keys(DATASETS).map(load));
  const hits = [];
  Object.keys(DATASETS).forEach(key => {
    (cache[key] || []).forEach(it => {
      const nm = (it[NAME_KEY[key]] || "").toLowerCase();
      const hay = nm + " " + JSON.stringify(it).toLowerCase();
      if (hay.includes(ql)) hits.push({ key, it, rank: nm.includes(ql) ? 0 : 1 });
    });
  });
  hits.sort((a, b) => a.rank - b.rank || DATASETS[a.key].label.localeCompare(DATASETS[b.key].label));
  searchHits = hits;
  current = "__search__";
  switchView("codex");
  document.querySelectorAll("#nav button").forEach(b => b.classList.remove("active"));
  $("browse-eyebrow").textContent = "Search of the Whole Realm";
  $("browse-title").textContent = `“${q}”`;
  $("browse-blurb").textContent = hits.length
    ? `${hits.length} ${hits.length === 1 ? "entry" : "entries"} found across every volume of the Codex. Choose one to read its full record.`
    : "No volume answers to that name. Try a house, a sphere, a seam, or a lamp.";
  $("filter-chips").innerHTML = "";
  searchInput.value = "";
  results.innerHTML = "";
  if (!hits.length) { results.innerHTML = "<p class='hint'>The clerks find nothing. Silence, in this archive, is also filed.</p>"; return; }
  const back = () => runGlobalSearch(searchQuery);
  hits.forEach(({ key, it }) => results.appendChild(cardFor(key, it, { src: true, back })));
}

/* ---------- Atlas ---------- */
let atlasFilter = "All";
async function buildAtlas() {
  const towns = await load("towns");
  const pins = $("atlas-pins"), chips = $("atlas-chips"), listEl = $("atlas-list");
  if (!pins) return;
  const regions = ["All", ...new Set(towns.map(t => t.region))];
  chips.innerHTML = "";
  regions.forEach(r => {
    const c = document.createElement("button");
    c.className = "chip" + (r === "All" ? " active" : "");
    c.textContent = r;
    c.onclick = () => { atlasFilter = r; chips.querySelectorAll(".chip").forEach(x => x.classList.toggle("active", x === c)); paintAtlas(towns); };
    chips.appendChild(c);
  });
  paintAtlas(towns);
  selectTown(towns.find(t => t.id === "alderhelm") || towns[0], towns);
}
function paintAtlas(towns) {
  const pins = $("atlas-pins"), listEl = $("atlas-list");
  pins.innerHTML = ""; listEl.innerHTML = "";
  towns.filter(t => atlasFilter === "All" || t.region === atlasFilter).forEach(t => {
    if (t.atlas) {
      const p = document.createElement("button");
      p.className = "pin" + (t.type === "capital" ? " capital" : "");
      p.dataset.name = t.name; p.dataset.town = t.id;
      p.style.left = t.atlas.x + "%"; p.style.top = t.atlas.y + "%";
      p.title = t.name;
      p.onclick = () => selectTown(t, towns);
      pins.appendChild(p);
    }
    const b = document.createElement("button");
    b.className = "atlas-item"; b.dataset.town = t.id;
    b.textContent = t.name;
    b.onclick = () => selectTown(t, towns);
    listEl.appendChild(b);
  });
}
function selectTown(t, towns) {
  document.querySelectorAll(".pin, .atlas-item").forEach(el => el.classList.toggle("active", el.dataset.town === t.id));
  $("atlas-panel").innerHTML = `
    <p class="region">${t.region} · ${t.type}</p>
    <h3>${t.name}</h3>
    <p>${t.description}</p>
    <dl><dt>Population</dt><dd>${t.population.toLocaleString()}</dd>
        <dt>Notable</dt><dd>${(t.notable || []).join(", ") || "—"}</dd>
        ${t.services ? `<dt>Inn</dt><dd>${t.services.inn}</dd><dt>Defence</dt><dd>${t.services.defence}</dd>` : ""}</dl>
    <p style="margin-top:14px"><button class="btn btn-small" id="atlas-open-codex">Open in the Codex</button></p>`;
  $("atlas-open-codex").onclick = () => openDetail("towns", t, () => { switchView("atlas"); paintAtlas(towns); });
}

/* ---------- Crown wing: offices preview ---------- */
async function buildCrownOffices() {
  const wrap = $("crown-offices");
  if (!wrap) return;
  const offices = await load("government");
  wrap.innerHTML = "";
  offices.forEach(it => wrap.appendChild(cardFor("government", it, {
    back: () => { switchView("crown"); buildCrownOffices(); }
  })));
}

/* ---------- Chronicle & scrolls & quests ---------- */
function buildChronicle() {
  const tl = $("timeline");
  if (tl) {
    tl.innerHTML = TIMELINE.map(e => `
      <article class="tl-item${e.dread ? " dread" : ""}">
        <p class="tl-moon">${e.moon}</p><h3>${e.title}</h3><p>${e.text}</p>
        <a href="${e.href}">${e.link} →</a>
      </article>`).join("");
  }
  const sc = $("scrolls");
  if (sc) {
    sc.innerHTML = SCROLLS.map(([file, title, when, blurb]) => `
      <a class="scroll-card" href="../chronicles/${file}">
        <span class="when">${when}</span><b>${title}</b><span>${blurb}</span></a>`).join("");
  }
  const qb = $("quest-board");
  if (qb) {
    qb.innerHTML = QUESTS.map(q => `
      <article class="quest-card">
        <p class="posted">${q.posted}</p><h3>${q.title}</h3>
        <p>${q.charge}</p><p class="price">The Price — ${q.price}</p>
        <a href="${q.href}">Read the charge →</a>
      </article>`).join("");
  }
}

/* ---------- Stats ---------- */
async function buildStats() {
  try {
    // Load every volume once: fills the sidebar counts and warms global search.
    await Promise.all(Object.keys(DATASETS).map(k => load(k).catch(() => [])));
    const towns = cache.towns || [];
    $("stat-souls").textContent = towns.reduce((s, t) => s + t.population, 0).toLocaleString();
    $("stat-volumes").textContent = Object.keys(DATASETS).length;
  } catch (e) { /* static figures already in place */ }
}

/* ---------- The Royal Ledger (Year 412 tally, interactive) ---------- */
const ledgerEl = $("ledger");
let tally = null;
async function initLedger() {
  if (!ledgerEl || tally) return;
  const verdict = $("ledger-verdict");
  try {
    const res = await fetch(`${SOURCE}/economy.json`);
    if (!res.ok) throw new Error(`economy.json (${res.status})`);
    tally = (await res.json()).treasury412;
    ledgerEl.querySelectorAll("input[type=checkbox]").forEach(cb => cb.addEventListener("change", renderLedger));
    ledgerEl.querySelectorAll("[data-quarter]").forEach(btn => {
      btn.addEventListener("click", () => {
        ledgerQuarter = btn.dataset.quarter;
        ledgerEl.querySelectorAll("[data-quarter]").forEach(x => x.classList.toggle("active", x === btn));
        renderLedger();
      });
    });
    const stat = $("stat-tally");
    if (stat && tally.closingCoinChest !== undefined) stat.textContent = tally.closingCoinChest.toLocaleString() + " Cr";
    renderLedger();
  } catch (e) {
    verdict.textContent = "The tally could not be read. Serve the repo from its root (python3 -m http.server 8000) so /data resolves.";
  }
}
function on(id) { const el = $(id); return el && el.checked; }
/* Fiscal quarters of the Alderic year — shares set down in codex/finance.md
   and mirrored in tools/tally_ledger.py. Income/expenditure are the year's
   coin, divided as the moons actually deliver it. */
const LEDGER_QUARTERS = {
  "Seed-Bloom":  { income: 0.15, expense: 0.22, note: "Sowing — the levy musters, tolls thin" },
  "Hay-Gold":    { income: 0.45, expense: 0.20, note: "Harvest — grain rent in, chest at its fullest" },
  "Fade-Bone":   { income: 0.18, expense: 0.30, note: "The Veil & deep watch — dearest defence, least income" },
  "Still-Frost": { income: 0.22, expense: 0.28, note: "Tally & winter — oaths renewed, debts called or rolled" },
};
let ledgerQuarter = "Still-Frost";
function renderLedger() {
  if (!tally) return;
  const q = LEDGER_QUARTERS[ledgerQuarter];
  let coinIn = Math.round(tally.incomeCoinRealised * q.income);
  let coinOut = Math.round(tally.expenditureCoin * q.expense);
  const notes = [];
  if (on("lg-seam"))     { coinIn += 5500; notes.push("the seam opens — royalty restored, and whatever sings beneath it listens harder"); }
  if (on("lg-tolls"))    { coinIn += 4020; notes.push("tolls raised a fifth — if the Council and the boatmen allow it"); }
  if (on("lg-farshore")) { coinIn += 6000; notes.push("far-shore customs ruled and levied at last"); }
  if (on("lg-grain"))    { coinIn += 7000; notes.push("the grain surplus sold — and every loaf in the Crownlands halves in price"); }
  if (on("lg-thornwood")){ coinOut += 1800; notes.push("the Thornwood arrears cleared: three names paid for, in coin at last"); }
  if (on("lg-south"))    { coinOut += 4800; notes.push("the Iron Brothers renewed all year — half in iron, half in names spoken at the fire"); }
  const chest = coinIn - coinOut;
  const fmt = n => n.toLocaleString() + " Cr";
  $("val-in").textContent = fmt(coinIn);
  $("val-out").textContent = fmt(coinOut);
  const max = Math.max(coinIn, coinOut, 1);
  $("bar-in").style.width = (coinIn / max * 100) + "%";
  $("bar-out").style.width = (coinOut / max * 100) + "%";
  const kindFlow = Math.round(tally.incomeInKind * q.income - tally.expenditureInKindSupplied * q.expense);
  let verdict;
  if (chest >= 0) verdict = `Chest ${fmt(chest)} to spare this quarter — on paper. The barns, the bond and the Hand will still have their say before Frostmoon.`;
  else if (chest >= -10000) verdict = `Short by ${fmt(-chest)} this quarter: the Embervein bond rolled once more, or Kerrin’s silver again — at the Hand’s renewed price.`;
  else verdict = `Short by ${fmt(-chest)} this quarter: no tally covers this. Something must give — a toll, a seam, a muster, or a name.`;
  verdict += !notes.length
    ? ` As the Council left it (${ledgerQuarter}: ${q.note.toLowerCase()}; kind stores ${kindFlow >= 0 ? "+" : ""}${kindFlow.toLocaleString()} Cr this quarter) — solvent in grain, empty in coin.`
    : " With your choices: " + notes.join("; ") + ".";
  $("ledger-verdict").textContent = verdict;
}

/* ---------- The News: True Word Press broadsheets, read live from data/press.json ---------- */
async function buildNews() {
  const wrap = $("news-issues");
  if (!wrap) return;
  try {
    const entries = await load("press");
    const items = entries.filter(e => e.type === "broadsheet item");
    wrap.innerHTML = "";
    items.forEach(it => {
      const card = document.createElement("article");
      card.className = "news-card";
      card.innerHTML = `<p class="posted">True Word Press · ${it.keeper}</p><h3>${it.name}</h3><p>${it.description}</p><p class="mark">Mark — ${it.status}</p>`;
      card.title = "Open in the Press volume";
      card.style.cursor = "pointer";
      card.onclick = () => openDetail("press", it, () => switchView("news"));
      wrap.appendChild(card);
    });
  } catch (e) {
    wrap.innerHTML = "<p class='hint'>The broadsheet could not be read. Serve the repo from its root (python3 -m http.server 8000) so /data resolves.</p>";
  }
}

/* ---------- Boot ---------- */
buildChronicle();
buildNews();
buildStats();
buildAtlas().catch(() => {});
buildCrownOffices().catch(() => {});
initLedger();
