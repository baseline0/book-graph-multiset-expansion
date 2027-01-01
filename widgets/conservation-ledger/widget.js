import { classifyRegime, computeDiff, normalizeMultiset, sumAllocations } from "./kernel.mjs";

function renderChips(container, ms) {
  container.replaceChildren();
  const norm = normalizeMultiset(ms);
  const entries = Object.entries(norm);
  if (entries.length === 0) {
    const empty = document.createElement("span");
    empty.className = "chip";
    empty.textContent = "empty";
    container.appendChild(empty);
    return;
  }
  for (const [sym, cnt] of entries) {
    const chip = document.createElement("span");
    chip.className = "chip";
    chip.textContent = `${sym}: ${cnt}`;
    container.appendChild(chip);
  }
}

function renderExample(ex) {
  document.getElementById("example-desc").textContent = ex.description;
  const after = sumAllocations(ex.allocations);
  const regime = classifyRegime(ex.before, after);
  const diff = computeDiff(ex.before, after);

  renderChips(document.getElementById("before-bar"), ex.before);
  renderChips(document.getElementById("after-bar"), after);

  const allocList = document.getElementById("alloc-list");
  allocList.replaceChildren();
  for (const [vid, ms] of Object.entries(ex.allocations)) {
    const box = document.createElement("div");
    box.className = "alloc-node";
    const parts = Object.entries(normalizeMultiset(ms)).map(([s, c]) => `${s}:${c}`).join(", ");
    box.textContent = `${vid} -> {${parts}}`;
    allocList.appendChild(box);
  }

  const badge = document.getElementById("regime-badge");
  badge.textContent = regime;
  badge.className = `badge ${regime}`;

  const diffRow = document.getElementById("diff-row");
  diffRow.replaceChildren();
  for (const row of diff) {
    const chip = document.createElement("span");
    chip.className = `chip ${row.status}`;
    const sign = row.delta > 0 ? `+${row.delta}` : `${row.delta}`;
    chip.textContent = `${row.symbol} (${sign})`;
    diffRow.appendChild(chip);
  }
}

async function init() {
  const res = await fetch("./data.json");
  const data = await res.json();
  const select = document.getElementById("example-select");
  for (const ex of data.examples) {
    const opt = document.createElement("option");
    opt.value = ex.id;
    opt.textContent = ex.title;
    select.appendChild(opt);
  }

  const pickFromHash = () => {
    const params = new URLSearchParams(window.location.hash.replace(/^#/, ""));
    const id = params.get("example");
    const found = data.examples.find((ex) => ex.id === id) || data.examples[0];
    select.value = found.id;
    renderExample(found);
  };

  select.addEventListener("change", () => {
    window.location.hash = `example=${encodeURIComponent(select.value)}`;
    const found = data.examples.find((ex) => ex.id === select.value);
    if (found) renderExample(found);
  });
  window.addEventListener("hashchange", pickFromHash);
  pickFromHash();
}

init();
