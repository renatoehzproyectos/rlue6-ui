const screens = {
  "main-menu": {
    image: "/public/references/main-menu.png",
    label: "MAIN MENU · REFERENCIA RECTIFICADA",
    description: "Menú principal · selección PLAY.",
    alt: "Menú principal de Rocket League UE6",
    hotspots: [
      {x:0.01,y:0.265,w:0.245,h:0.105,screen:"selector",title:"PLAY"},
      {x:0.02,y:0.38,w:0.20,h:0.075,screen:"garage",title:"GARAGE"}
    ]
  },
  "selector": {
    image: "/public/references/selector.png",
    label: "MODE SELECTOR · REFERENCIA RECTIFICADA",
    description: "Selector de modos · UNRANKED 2V2, JUEGO LIBRE y PARTIDO PERSONALIZADO.",
    alt: "Selector de modos de juego",
    hotspots: [
      {x:0.07,y:0.09,w:0.30,h:0.78,screen:"gameplay",title:"UNRANKED 2V2"},
      {x:0.39,y:0.10,w:0.27,h:0.75,screen:"gameplay",title:"JUEGO LIBRE"},
      {x:0.65,y:0.10,w:0.25,h:0.75,screen:"gameplay",title:"PARTIDO PERSONALIZADO"}
    ]
  },
  "garage": {
    image: "/public/references/garage.png",
    label: "GARAGE · REFERENCIA RECTIFICADA",
    description: "Garaje · categoría RASTRO, cuadrícula de objetos y panel de información.",
    alt: "Garaje de Rocket League UE6",
    hotspots: [
      {x:0.77,y:0.43,w:0.22,h:0.08,screen:"main-menu",title:"ACCIONES DE OBJETO"},
      {x:0.77,y:0.52,w:0.22,h:0.08,screen:"main-menu",title:"PERSONALIZAR"}
    ]
  },
  "gameplay": {
    image: "/public/references/gameplay.png",
    label: "GAMEPLAY HUD · REFERENCIA RECTIFICADA",
    description: "HUD de gameplay · boost infinito y lista de acciones visibles en la captura.",
    alt: "HUD de Rocket League UE6 durante gameplay",
    hotspots: []
  }
};

const img = document.getElementById("referenceImage");
const frame = document.getElementById("gameFrame");
const hotspots = document.getElementById("hotspots");
const label = document.getElementById("frameLabel");
const desc = document.getElementById("screenDescription");
const viewer = document.getElementById("viewer");
const assetView = document.getElementById("assetView");
let current = "main-menu";

function showScreen(key) {
  if (!screens[key]) return;
  current = key;
  const s = screens[key];
  img.src = s.image;
  img.alt = s.alt;
  label.textContent = s.label;
  desc.textContent = s.description;
  hotspots.innerHTML = "";
  s.hotspots.forEach(h => {
    const b = document.createElement("button");
    b.className = "hotspot";
    b.style.cssText = `left:${h.x*100}%;top:${h.y*100}%;width:${h.w*100}%;height:${h.h*100}%`;
    b.title = h.title;
    b.setAttribute("aria-label", h.title);
    b.addEventListener("click", () => showScreen(h.screen));
    hotspots.appendChild(b);
  });
  viewer.classList.remove("hidden");
  assetView.classList.add("hidden");
  document.querySelectorAll(".tab").forEach(t => t.classList.toggle("active", t.dataset.screen === key));
}
document.querySelectorAll(".tab").forEach(t => t.addEventListener("click", () => {
  if (t.dataset.screen === "assets") showAssets();
  else showScreen(t.dataset.screen);
}));

const infoModal = document.getElementById("infoModal");
document.getElementById("infoBtn").addEventListener("click", () => infoModal.classList.remove("hidden"));
document.getElementById("closeInfo").addEventListener("click", () => infoModal.classList.add("hidden"));
infoModal.addEventListener("click", e => { if (e.target === infoModal) infoModal.classList.add("hidden"); });
document.getElementById("fitBtn").addEventListener("click", () => document.body.classList.toggle("fit-mode"));
document.addEventListener("keydown", e => {
  if (e.key === "Escape") infoModal.classList.add("hidden");
  if (e.key === "1") showScreen("main-menu");
  if (e.key === "2") showScreen("selector");
  if (e.key === "3") showScreen("garage");
  if (e.key === "4") showScreen("gameplay");
});

let manifest = [];
let activeFilter = "all";
async function showAssets() {
  viewer.classList.add("hidden");
  assetView.classList.remove("hidden");
  document.querySelectorAll(".tab").forEach(t => t.classList.toggle("active", t.dataset.screen === "assets"));
  if (!manifest.length) {
    try {
      const r = await fetch("/public/assets-manifest.json");
      manifest = await r.json();
    } catch { manifest = []; }
    const cats = ["all", ...new Set(manifest.map(a => a.category))];
    const filters = document.getElementById("assetFilters");
    filters.innerHTML = "";
    cats.forEach(cat => {
      const b = document.createElement("button");
      b.className = "filter" + (cat === "all" ? " active" : "");
      b.textContent = cat === "all" ? "Todos" : cat;
      b.addEventListener("click", () => {
        activeFilter = cat;
        filters.querySelectorAll("button").forEach(x => x.classList.toggle("active", x === b));
        renderAssets();
      });
      filters.appendChild(b);
    });
  }
  renderAssets();
}
function renderAssets() {
  const q = document.getElementById("assetSearch").value.toLowerCase();
  const grid = document.getElementById("assetGrid");
  const filtered = manifest.filter(a => (activeFilter === "all" || a.category === activeFilter) && (a.name.toLowerCase().includes(q) || a.category.toLowerCase().includes(q)));
  grid.innerHTML = "";
  filtered.forEach(a => {
    const card = document.createElement("div");
    card.className = "asset-card";
    const image = document.createElement("img");
    image.src = a.path;
    image.alt = a.name;
    const name = document.createElement("span");
    name.className = "asset-name";
    name.textContent = a.name;
    const category = document.createElement("small");
    category.textContent = a.category;
    card.append(image, name, category);
    card.addEventListener("click", () => window.open(a.path, "_blank", "noopener"));
    grid.appendChild(card);
  });
  if (!filtered.length) grid.innerHTML = '<p style="color:#9aa9bd">No se encontraron assets.</p>';
}
document.getElementById("assetSearch").addEventListener("input", renderAssets);
showScreen("main-menu");
