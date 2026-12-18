const form = document.querySelector("form");
const {q, on: system, proof, sort, ready} = form.elements;
const grid = document.querySelector("section");
const cards = [...grid.querySelectorAll("article")];
const clean = value => value.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f’']/g, "");
const text = new Map(cards.map(card => [card, clean(card.textContent + " " + card.dataset.search)]));
function draw() {
  const words = clean(q.value).trim().split(/\s+/);
  let count = 0;
  const order = sort.value;
  const sorted = [...cards];
  if (order) sorted.sort((a,b) => a.dataset[order].localeCompare(b.dataset[order]));
  for (const card of sorted) {
    const d = card.dataset;
    card.hidden = !!((ready.checked && d.ready !== "yes") ||
      (system.value && d.system !== system.value) ||
      (proof.value && d.kind !== proof.value) ||
      !words.every(word => text.get(card).includes(word)));
    if (!card.hidden) count++;
  }
  if (grid.dataset.sort !== order) {
    grid.replaceChildren(...sorted);
    grid.dataset.sort = order;
  }
  document.getElementById("count").textContent = count + " of " + cards.length + " ports";
  document.getElementById("empty").hidden = count !== 0;
}
function apply() {
  if (ready.checked && system.value && !system.value.startsWith("PortMaster")) system.value = "";
  const state = new URLSearchParams();
  for (const [k,v] of new FormData(form)) if (v) state.set(k,v);
  history.replaceState(null,"","#"+state);
  draw();
}
function restore() {
  const state = new URLSearchParams(location.hash.slice(1));
  form.reset();
  q.value = state.get("q") || "";
  for (const e of [system,proof,sort]) {
    e.value = state.get(e.name) || "";
    if (e.selectedIndex < 0) e.selectedIndex = 0;
  }
  ready.checked = state.get("ready")==="1";
  draw();
}
form.addEventListener("submit", e=>e.preventDefault());
form.addEventListener("input",e=>{
  if(e.target===ready && ready.checked) {system.value="";proof.value=""}
  if(e.target===system || e.target===proof) ready.checked=false;
  apply();
});
document.getElementById("clear").onclick=()=>{form.reset();apply()};
window.addEventListener("hashchange",restore);
restore();
form.hidden=false;
