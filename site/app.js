// The Codex of Alderich — a build-free viewer that reads /data/*.json
const SOURCE = "../data";

const DATASETS = {
  spells:    { label: "Spells",    file: "spells.json",    title: "Spells of the Nine Spheres" },
  monsters:  { label: "Bestiary",  file: "monsters.json",  title: "The Bestiary" },
  artifacts: { label: "Artifacts", file: "artifacts.json", title: "Artifacts of Power" },
  heroes:    { label: "Heroes",    file: "heroes.json",    title: "Heroes of the Realm" },
  factions:  { label: "Factions",  file: "factions.json",  title: "Factions & Houses" },
  towns:     { label: "Towns",     file: "towns.json",     title: "Settlements of Alderich" },
};

// Which array key inside each JSON holds the list, and the display name field.
const LIST_KEY = {
  spells: "spells", monsters: "monsters", artifacts: "artifacts",
  heroes: "classes", factions: "factions", towns: "towns",
};
const NAME_KEY = {
  spells: "name", monsters: "name", artifacts: "name",
  heroes: "class", factions: "name", towns: "name",
};

let cache = {};        // dataset -> array
let spellNames = {};   // id -> name (for cross-refs)
let current = null;    // active dataset key

const nav = document.getElementById("nav");
const home = document.getElementById("home");
const browse = document.getElementById("browse");
const browseTitle = document.getElementById("browse-title");
const results = document.getElementById("results");
const search = document.getElementById("search");

// Build nav
Object.entries(DATASETS).forEach(([key, d]) => {
  const b = document.createElement("button");
  b.textContent = d.label;
  b.dataset.key = key;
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
  return list;
}

async function openDataset(key) {
  current = key;
  home.classList.add("hidden");
  browse.classList.remove("hidden");
  browseTitle.textContent = DATASETS[key].title;
  document.querySelectorAll("#nav button").forEach(b => b.classList.toggle("active", b.dataset.key === key));
  search.value = "";
  results.innerHTML = "<p class='hint'>Summoning the records&hellip;</p>";
  try {
    const list = await load(key);
    renderList(list, "");
  } catch (e) {
    results.innerHTML = `<p class='err'>${e.message}. Serve the repo from its root (python3 -m http.server 8000) so /data resolves.</p>`;
  }
}

function renderList(list, q) {
  const key = current;
  const ql = q.trim().toLowerCase();
  const items = list.filter(it => {
    const nm = (it[NAME_KEY[key]] || "").toLowerCase();
    return !ql || nm.includes(ql) || JSON.stringify(it).toLowerCase().includes(ql);
  });
  if (!items.length) { results.innerHTML = "<p class='hint'>No entries match.</p>"; return; }
  results.innerHTML = "";
  items.forEach(it => results.appendChild(cardFor(key, it)));
}

function cardFor(key, it) {
  const card = document.createElement("div");
  card.className = "card";
  const name = it[NAME_KEY[key]];
  let tag = "";
  if (key === "artifacts") tag = `<span class="tag badge b-${it.tier}">${it.tier}</span>`;
  else if (key === "monsters") tag = `<span class="tag">${it.category}</span>`;
  else if (key === "heroes") tag = `<span class="tag">${it.sphere} sphere</span>`;
  else if (key === "factions") tag = `<span class="tag">${it.alignment}</span>`;
  else if (key === "towns") tag = `<span class="tag">${it.region}</span>`;
  else if (key === "spells") tag = `<span class="tag">${it.sphere} &middot; T${it.tier}</span>`;
  const desc = it.description || "";
  card.innerHTML = `<h3>${name}</h3>${tag}<p>${desc}</p>`;
  card.onclick = () => showDetail(key, it);
  return card;
}

function showDetail(key, it) {
  const name = it[NAME_KEY[key]];
  const rows = [];
  const add = (k, v) => { if (v !== undefined && v !== null && v !== "") rows.push([k, v]); };

  if (key === "spells") {
    add("Sphere", it.sphere); add("Tier", it.tier); add("Mana", it.mana);
    add("Effect", it.effect); add("Lore", it.description);
  } else if (key === "monsters") {
    add("Category", it.category); add("Hit Dice", it.hd); add("Armor Class", it.ac);
    add("Speed", it.speed + " ft"); add("Resistances", (it.resistances||[]).join(", ") || "—");
    add("Loot", (it.loot||[]).join(", ") || "—"); add("Lore", it.description);
  } else if (key === "artifacts") {
    add("Tier", `<span class="badge b-${it.tier}">${it.tier}</span>`);
    add("Type", it.type); add("Power", it.power);
    if (it.curse) add("Curse", it.curse);
    add("Lore", it.description);
  } else if (key === "heroes") {
    add("Sphere", it.sphere); add("Oath", it.oath);
    add("Starting Spells", (it.startingSpells||[]).map(id => spellNames[id] || id).join(", "));
    add("Lore", it.description);
  } else if (key === "factions") {
    add("Type", it.type); add("Alignment", it.alignment); add("Sigil", it.sigil);
    add("Leader", it.leader); add("Lore", it.description);
  } else if (key === "towns") {
    add("Region", it.region); add("Type", it.type); add("Population", it.population.toLocaleString());
    add("Notable", (it.notable||[]).join(", ") || "—"); add("Lore", it.description);
  }

  const dl = rows.map(([k, v]) => `<dt>${k}</dt><dd>${v}</dd>`).join("");
  const detail = document.createElement("div");
  detail.className = "detail";
  detail.innerHTML = `<h3>${name}</h3><div class="meta"></div><dl>${dl}</dl>
    <button class="back">&larr; Back to the volume</button>`;
  detail.querySelector(".back").onclick = () => renderList(cache[key], search.value);
  results.innerHTML = "";
  results.appendChild(detail);
}

search.addEventListener("input", () => { if (current) renderList(cache[current], search.value); });
