/* This file is embedded together with the generated fictional campaign. */
const $ = (id) => document.getElementById(id);
const $$ = (sel) => Array.from(document.querySelectorAll(sel));
const safe = (val) =>
  String(val ?? "").replace(
    /[&<>"']/g,
    (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[ch]
  );
const money = (cents) => "$" + (cents / 100).toFixed(2);
const when = (date) =>
  new Intl.DateTimeFormat("en-GB", {
    day: "numeric",
    month: "short",
    year: "numeric",
    timeZone: "UTC",
  }).format(new Date(date + "T00:00:00Z"));
const dayDiff = (earlier, later) => Math.round((Date.parse(later) - Date.parse(earlier)) / 86400000);
const icons = {
  terminal: '<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m6 9 3 3-3 3m6 0h5"/>',
  people: '<circle cx="9" cy="8" r="3.6"/><path d="M2 20v-1.6C2 15.6 5.2 14 9 14s7 1.6 7 4.4V20zM16 5a3.3 3.3 0 0 1 0 6.4M18 14.5c2.6.7 4 2.2 4 4.3V20h-3"/>',
  chart: '<path d="M4 20V11h3v9zM10.5 20V4h3v16zM17 20V8h3v12z"/>',
  link: '<path d="M10 13.5a4.9 4.9 0 0 0 7.3.4l3-3a5 5 0 0 0-7.1-7.1l-1.6 1.6M14 10.5a4.9 4.9 0 0 0-7.3-.4l-3 3a5 5 0 1 0 7.1 7.1l1.6-1.6"/>',
  copy: '<rect x="8" y="8" width="13" height="13" rx="2.4"/><path d="M5 16a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2"/>',
  download: '<path d="M12 3v12m-5-5 5 5 5-5M4 16v3a1.5 1.5 0 0 0 1.5 1.5h13A1.5 1.5 0 0 0 20 19v-3"/>',
  github:
    '<path fill="currentColor" stroke="none" d="M12 .7a11.6 11.6 0 0 0-3.66 22.6c.58.1.8-.26.8-.56v-2.16c-3.25.71-3.93-1.38-3.93-1.38-.53-1.36-1.3-1.71-1.3-1.71-1.05-.72.08-.71.08-.71 1.18.08 1.79 1.2 1.79 1.2 1.04 1.8 2.74 1.28 3.41.98.11-.76.41-1.27.74-1.56-2.59-.29-5.31-1.3-5.31-5.75 0-1.26.46-2.31 1.2-3.12-.12-.29-.52-1.48.12-3.09 0 0 .99-.32 3.2 1.2a11.31 11.31 0 0 1 5.84 0c2.21-1.52 3.2-1.2 3.2-1.2.64 1.61.24 2.8.12 3.09.75.81 1.19 1.86 1.19 3.12 0 4.46-2.72 5.45-5.32 5.74.42.36.79 1.06.79 2.13v3.22c0 .31.21.67.81.56A11.6 11.6 0 0 0 12 .7Z"/>',
  down: '<path d="m6 9 6 6 6-6"/>',
  left: '<path d="m14.5 6-6 6 6 6"/>',
  right: '<path d="m9.5 6 6 6-6 6"/>',
  return: '<path d="M20 12H4m6-6-6 6 6 6"/>',
  external: '<path d="M6 18 18 6M7 6h11v11"/>',
  close: '<path d="M6 6l12 12M6 18 18 6"/>',
  check: '<path d="m4 12 5 5 11-11"/>',
  review: '<circle cx="12" cy="12" r="9"/><path d="m8 12 2.6 2.6 5.6-5.6"/>',
  edit: '<path d="m4 15-1 6 6-1L21 8a2 2 0 0 0 0-3l-2-2a2 2 0 0 0-3 0zM13 6l5 5"/>',
  hold: '<circle cx="12" cy="12" r="9"/><path d="M10 9v6m4-6v6"/>',
  skip: '<circle cx="12" cy="12" r="9"/><path d="M5.7 18.3 18.3 5.7"/>',
  search: '<circle cx="10.5" cy="10.5" r="7"/><path d="m16 16 5 5"/>',
  source:
    '<path d="M15 4H6a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9l-5-5Zm-1 0v6h6M8 13h8m-8 4h6"/>',
  reset: '<path d="M3 4v6h6M3.3 10a9 9 0 1 1 1 7"/>',
  history: '<path d="M3 4v6h6M3.3 10a9 9 0 1 1 1 7M12 7.5v5l3 2"/>',
  replay:
    '<path d="M4.5 8A8 8 0 1 1 4 15M4.5 3v5h5"/><path d="m10 9 5 3-5 3z" fill="currentColor" stroke-width="1"/>',
  filter: '<path d="M3 6h18M6 12h12m-9 6h6"/>',
  building:
    '<rect x="4" y="3" width="12" height="18" rx="2"/><path d="M16 9h3a2 2 0 0 1 2 2v10h-5M8 7h1m2 0h1m-4 4h1m2 0h1m-4 4h1m2 0h1M9 21v-3h2v3"/>',
  info: '<circle cx="12" cy="12" r="9"/><path d="M12 16v-5m0-3h.01"/>',
};
function icon(key, extra = "") {
  return '<svg class="ico ' + extra + '" viewBox="0 0 24 24" aria-hidden="true">' + icons[key] + "</svg>";
}
$$("[data-icon]").forEach((node) => {
  node.outerHTML = icon(node.dataset.icon);
});

// Marks belong to the invented companies in this exercise.
const marks = {
  alder: [
    "#2464cf",
    '<path d="M.8 21.3 11.5 2h5L5.9 21.3zM8.2 21.3 17.45 4.4 23.3 21.3h-5.1l-2.1-7.1-3.1 7.1z"/>',
  ],
  birch: [
    "#234d39",
    '<path d="M4 3h10.5a5 5 0 0 1 3.1 8.9A5 5 0 0 1 15 21H4zm5 3.5v4H13a2 2 0 1 0 0-4zm0 7v4h5a2 2 0 1 0 0-4z" fill-rule="evenodd"/>',
  ],
  cedar: [
    "#ea6738",
    '<path d="M22 8a10.5 10.5 0 1 0 0 8l-5.6-2a4.7 4.7 0 1 1 0-4z"/><circle cx="12.3" cy="12" r="2.6"/>',
  ],
  dune: ["#333b4b", '<path d="M1 18 9 3h4L5 18zm6 0L15 3h4l-8 15zm6 0 6-11 4 11z"/>'],
  elm: ["#577648", '<path d="M4 2h16l-6 6H4zM4 9h13l-6 6H4zM4 16h16l-6 6H4z"/>'],
  fennel: [
    "#ae5735",
    '<path d="M12 22c-2-8 10-9 10-17-10 0-12 6-10 17ZM10 22C13 13 3 12 2 8c0 12 7 8 8 14Zm1-12C5 7 9 3 11 1c2 2 6 6 0 9Z"/>',
  ],
  grove: [
    "#167269",
    '<path d="M10 2a10 10 0 0 0 0 20zM12 2a10 10 0 0 1 10 10H12zm0 12h10a10 10 0 0 1-10 8z"/>',
  ],
  heath: ["#6b64bc", '<path d="M2 4h6v6h8V4h6v6l-6 6v4h-6v-6H2z"/>'],
  indigo: [
    "#5256be",
    '<rect x="3" y="7" width="5" height="14" rx="2.5"/><rect x="10" y="2" width="5" height="19" rx="2.5"/><rect x="17" y="5" width="5" height="16" rx="2.5"/>',
  ],
  juniper: [
    "#9d5739",
    '<path d="M14 2h7v12a9 9 0 0 1-18 0h6a2.5 2.5 0 1 0 5 0z"/><circle cx="7" cy="7" r="3"/>',
  ],
  kelp: ["#278d70", '<path d="M2 3h6v18H2zM10 12 15 3h7l-6 9 6 9h-7z"/>'],
  linden: ["#6448b2", '<path d="m7 1 5 4v10l10 4-5 4L2 17V5z"/><path d="m14 4 7 4-7 4z"/>'],
  maple: ["#c24147", '<path d="m2 20 1-16 9 7 9-7 1 16h-5l-1-7-4 4-4-4-1 7z"/>'],
  north: ["#365b83", '<path d="M2 3h20v6H8v12H2zM10 11h10v5H10z"/>'],
};
function logo(id) {
  const [ink, shape] = marks[id === "alder-alt" ? "alder" : id];
  return '<svg class="logo" viewBox="0 0 24 24" fill="' + ink + '" aria-hidden="true">' + shape + "</svg>";
}
const titleCase = (s) => s[0].toUpperCase() + s.slice(1);
const company = (id) => titleCase(D.roster[id].domain.split(".")[0]);
const display = (id) => (id === "alder-alt" ? "Alder 2" : company(id));
const order = [
  "alder",
  "birch",
  "cedar",
  "linden",
  "maple",
  "dune",
  "elm",
  "alder-alt",
  "fennel",
  "grove",
  "kelp",
  "north",
  "heath",
  "indigo",
  "juniper",
];
const groups = [
  {
    id: "review",
    label: "For review",
    icon: "review",
    line: "#49b499",
    shade: "#e2f5ee",
    states: ["review"],
  },
  {
    id: "edit",
    label: "To write",
    icon: "edit",
    line: "#eaa452",
    shade: "#fcf1df",
    states: ["draft", "revise"],
  },
  { id: "lookup", label: "Lookups", icon: "search", line: "#9979ce", shade: "#f3eefe", states: ["enrich"] },
  { id: "hold", label: "On hold", icon: "hold", line: "#96a4bf", shade: "#ecf0f7", states: ["hold"] },
  { id: "skip", label: "Excluded", icon: "skip", line: "#d8867e", shade: "#feefeb", states: ["skip"] },
];
const stateNames = {
  review: "For review",
  draft: "Needs draft",
  revise: "Revise draft",
  enrich: "Lookup",
  hold: "On hold",
  skip: "Excluded",
};
const groupOf = (state) => groups.find((g) => g.states.includes(state));
const groupStyle = (g) => "--lane:var(--" + (g.id === "edit" ? "amber" : g.id) + ");--lane-bg:" + g.shade;
const original = D.cases["30-75"];
const phone = window.matchMedia("(max-width: 899px)");
const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
let days = 30,
  budget = 75,
  selected = "alder",
  filter = "all",
  spotlight = "",
  userKey = false;
const current = () => D.cases[days + "-" + budget];
const stateOf = (id) => current().rows[id][0];
const changed = (id) => stateOf(id) !== original.rows[id][0];
const changes = () => order.filter(changed);
function visibleContacts() {
  return order.filter(
    (id) => filter === "all" || (filter === "changes" ? changed(id) : filter === stateOf(id))
  );
}
document.addEventListener(
  "keydown",
  () => {
    userKey = true;
    document.documentElement.dataset.keyboard = "";
  },
  true
);
document.addEventListener(
  "pointerdown",
  () => {
    userKey = false;
    delete document.documentElement.dataset.keyboard;
  },
  true
);

let tween;
const trackData = new Map();
const SVG = "http://www.w3.org/2000/svg";
function addSvg(tag, attrs, parent = $("wires")) {
  const node = document.createElementNS(SVG, tag);
  Object.entries(attrs).forEach(([name, value]) => node.setAttribute(name, value));
  parent.append(node);
  return node;
}
function prepareMap() {
  const target = $("roster");
  for (const id of order) {
    const row = document.createElement("button");
    row.className = "row";
    row.dataset.id = id;
    row.innerHTML =
      logo(id) +
      '<span class="row-name">' +
      display(id) +
      '</span><span class="age">' +
      (D.roster[id].source ? D.roster[id].age + "d" : "") +
      '</span><span class="sr"></span>';
    row.onclick = () => {
      if (!visibleContacts().includes(id)) filter = "all";
      inspectContact(id, true);
    };
    row.onfocus = () => trace(id);
    row.onblur = () => trace(selected);
    row.onpointerenter = (e) => {
      if (e.pointerType === "mouse") trace(id);
    };
    row.onpointerleave = () => trace(selected);
    target.appendChild(row);
    trackData.set(id, {
      row,
      shadow: addSvg("path", { class: "trace-line", "data-route": id }),
      target: addSvg("path", { class: "trace-target", "data-route": id }),
      link: addSvg("path", { "data-route": id }),
      start: addSvg("rect", { x: 1, width: 3, rx: 1 }),
      end: addSvg("rect", { x: 296, width: 4, rx: 0.7 }),
    });
  }
  for (const g of groups) {
    const button = document.createElement("button");
    button.className = "bin";
    button.dataset.group = g.id;
    button.style.cssText = groupStyle(g);
    button.innerHTML = icon(g.icon) + "<span>" + g.label + '</span><span class="amount"></span>';
    button.onclick = () => chooseGroup(g);
    $("bins").append(button);
  }
  let lastHover;
  $("wires").onpointermove = (e) => {
    const key = e.target.dataset.route;
    if (e.pointerType === "mouse" && lastHover !== key) {
      lastHover = key;
      trace(key || selected);
    }
  };
  $("wires").onpointerleave = () => {
    lastHover = null;
    trace(selected);
  };
  $("wires").onclick = (e) => {
    const key = e.target.dataset.route;
    if (key) trackData.get(key).row.click();
  };
  $("roster").onkeydown = (e) => {
    if (!["ArrowUp", "ArrowDown", "Home", "End"].includes(e.key)) return;
    e.preventDefault();
    const ids = visibleContacts();
    const next =
      e.key === "Home"
        ? 0
        : e.key === "End"
          ? ids.length - 1
          : (ids.indexOf(e.target.dataset.id) + (e.key === "ArrowUp" ? -1 : 1) + ids.length) % ids.length;
    trackData.get(ids[next]).row.focus();
  };
}
function rowsByGroup(g) {
  return visibleContacts().filter((id) => g.states.includes(stateOf(id)));
}
function chooseGroup(group) {
  filter = "all";
  const ids = rowsByGroup(group);
  if (!ids.length) return;
  spotlight = spotlight === group.id ? "" : group.id;
  selected = ids[0];
  refresh();
  $("announcer").textContent = spotlight
    ? group.label + " includes " + ids.map(display).join(", ")
    : "Showing all paths";
}
function trace(id) {
  const emphasis = spotlight,
    focusRows = visibleContacts();
  for (const [key, line] of trackData) {
    const group = groupOf(stateOf(key));
    const dim = key !== id && ((emphasis && group.id !== emphasis) || !focusRows.includes(key));
    const isCurrent = key === id && !dim;
    const color = isCurrent ? "var(--pen)" : dim ? "var(--muted)" : group.line;
    line.link.setAttribute("fill", color);
    line.shadow.setAttribute("stroke", color);
    line.shadow.setAttribute("opacity", isCurrent ? 0.86 : 0);
    line.link.setAttribute(
      "opacity",
      dim ? 0.26 : isCurrent ? 0.93 : emphasis || filter !== "all" ? 0.74 : group.id === "hold" ? 0.44 : 0.51
    );
    for (const edge of [line.start, line.end]) {
      edge.setAttribute("fill", color);
      edge.setAttribute("opacity", dim ? 0.26 : 1);
    }
    if (isCurrent && $("wires").lastChild !== line.end)
      $("wires").append(line.shadow, line.target, line.link, line.start, line.end);
    line.row.classList.toggle("muted", !!dim);
    line.row.classList.toggle("traced", isCurrent && key !== selected);
  }
}
function drawTrack(item, y1, y2) {
  const start = 5.8,
    end = 3.55;
  const curve = (a, b) => "C126 " + a + " 170 " + b + " 297 " + b;
  item.link.setAttribute(
    "d",
    "M3 " +
      (y1 - start) +
      curve(y1 - start, y2 - end) +
      "V" +
      (y2 + end) +
      "C170 " +
      (y2 + end) +
      " 126 " +
      (y1 + start) +
      " 3 " +
      (y1 + start) +
      "Z"
  );
  const centerLine = "M3 " + y1 + curve(y1, y2);
  item.shadow.setAttribute("d", centerLine);
  item.target.setAttribute("d", centerLine);
  item.start.setAttribute("y", y1 - start);
  item.start.setAttribute("height", 2 * start);
  item.end.setAttribute("y", y2 - end - 0.2);
  item.end.setAttribute("height", 2 * end + 0.4);
  item.position = [y1, y2];
}
function route(animate = false) {
  cancelAnimationFrame(tween);
  const items = visibleContacts(),
    moves = [];
  for (const [key, line] of trackData) {
    const i = order.indexOf(key),
      inView = items.length > 0;
    line.row.hidden = !inView;
    [line.shadow, line.target, line.link, line.start, line.end].forEach(
      (el) => (el.style.display = inView ? "" : "none")
    );
    if (!inView) {
      line.position = null;
      continue;
    }
    const y1 = 32 * (i + 0.5);
    const state = stateOf(key),
      g = groupOf(state);
    const members = order.filter((key) => g.states.includes(stateOf(key)));
    const y2 = (groups.indexOf(g) + 0.5) * 96 + (members.indexOf(key) - (members.length - 1) / 2) * 8.25;
    const active = selected === key;
    line.row.tabIndex = items.includes(key) ? 0 : -1;
    line.row.querySelector(".sr").textContent =
      ", " +
      D.roster[key].role +
      ", " +
      stateNames[state] +
      (changed(key) ? ", changed from " + stateNames[original.rows[key][0]] : "");
    line.row.setAttribute("aria-pressed", active);
    line.row.classList.toggle("changed", changed(key));
    line.row.title = display(key) + " — " + stateNames[state];
    line.row.dataset.decision = state;
    if (animate && line.position && !reduce.matches && !userKey)
      moves.push({ line, from: line.position, to: [y1, y2] });
    else drawTrack(line, y1, y2);
  }
  $("empty").hidden = items.length > 0;
  $("emptyHeading").textContent = filter === "changes" ? "No decisions changed" : "No contacts in this group";
  $("emptyHint").textContent =
    filter === "changes"
      ? "Change the age limit or budget to compare decisions."
      : "Choose a different filter to see more contacts.";
  $$(".bin").forEach((el, i) => {
    const g = groups[i],
      n = order.filter((id) => g.states.includes(stateOf(id))).length;
    el.querySelector(".amount").textContent = n;
    el.disabled = !n || !items.length;
    el.title = "Highlight " + n + " contact" + (n === 1 ? "" : "s");
    el.setAttribute("aria-pressed", spotlight === g.id);
  });
  trace(selected);
  if (moves.length) {
    const started = performance.now();
    function step(time) {
      const progress = Math.min(1, Math.max(0, (time - started) / 250));
      const t = 1 - (1 - progress) ** 3;
      for (const { line, from, to } of moves)
        drawTrack(line, from[0] + (to[0] - from[0]) * t, from[1] + (to[1] - from[1]) * t);
      if (progress < 1) tween = requestAnimationFrame(step);
    }
    tween = requestAnimationFrame(step);
  }
}
function brief() {
  return (
    "Use the Gluely gtm skill with its fictional Harborline campaign. Find teams hiring in a new region. Try warm intros first. Use job posts from the last " +
    days +
    " days and allow " +
    money(budget) +
    " for lookups. Show the drafts, exclusions and evidence" +
    (selected ? ", especially for " + company(selected) + " (" + D.roster[selected].role + ")" : "") +
    ". Compare with the original 30-day window and $0.75 budget. Preview only. Do not send or spend anything."
  );
}
function inspectContact(id, open = false) {
  if (!visibleContacts().includes(id)) return;
  if (spotlight !== groupOf(stateOf(id)).id) spotlight = "";
  selected = id;
  refresh();
  if (phone.matches && open) openDetails();
  $("announcer").textContent = display(id) + ". " + stateNames[stateOf(id)] + ".";
}
function updateFilter() {
  const values = [
    ["all", "All contacts", order.length],
    ["changes", "Changed", changes().length],
    ...Object.entries(stateNames).map(([id, name]) => [id, name, current().counts[id]]),
  ];
  $("filter").innerHTML = values
    .map(([id, text, count]) => '<option value="' + id + '">' + text + " (" + count + ")</option>")
    .join("");
  $("filter").value = filter;
  const [key, , count] = values.find(([id]) => filter === id);
  const compact = {
    review: "Review",
    draft: "Write",
    revise: "Revise",
    enrich: "Lookup",
    hold: "Held",
    skip: "Skip",
    changes: "Changed",
  };
  $("contactCount").textContent = key === "all" ? count + " contacts" : compact[key] + " (" + count + ")";
}
function stepRecord(dir) {
  const ids = spotlight ? rowsByGroup(groups.find((g) => g.id === spotlight)) : visibleContacts();
  if (!ids.length) return;
  inspectContact(ids[(ids.indexOf(selected) + dir + ids.length) % ids.length]);
}
// Links only contain parameters from this fictional dataset. A shareable URL
// restores the same rule, contact and optional filter or highlighted group.
function campaignHash() {
  const focus = spotlight ? "group-" + spotlight : filter;
  const suffix = focus === "all" ? "" : "/" + focus;
  return "#wave/" + days + "/" + budget + "/" + (selected || "alder") + suffix;
}
// WebKit limits history writes. Show each decision immediately, but combine
// bursts of changes into one address-bar update for the latest selection.
let lastWrite = -Infinity;
let pendingLink;
function replaceLink(next) {
  clearTimeout(pendingLink);
  const from = location.hash;
  if (next === from) return;
  const write = () => {
    if (location.hash !== from) return;
    lastWrite = performance.now();
    try {
      history.replaceState(null, "", next);
    } catch {
      // Some local files cannot use replaceState. Keep the installer link usable.
      if (next.startsWith("#install/") || next.startsWith("#demo/")) location.hash = next;
    }
  };
  const wait = 150 - (performance.now() - lastWrite);
  if (wait > 0) pendingLink = setTimeout(write, Math.ceil(wait));
  else write();
}
function syncCampaignLink() {
  clearTimeout(pendingLink);
  if ($("wave").hidden) return;
  // Keep the original URL clean. File URLs can forbid history changes.
  if (
    (!location.hash || location.hash === "#wave") &&
    selected === "alder" &&
    days === 30 &&
    budget === 75 &&
    filter === "all" &&
    !spotlight
  )
    return;
  replaceLink(campaignHash());
}
function refresh(animate = false) {
  const items = visibleContacts();
  if (!items.includes(selected)) selected = items[0] || null;
  if (spotlight) {
    const members = rowsByGroup(groups.find((g) => g.id === spotlight));
    if (!members.length) spotlight = "";
    else if (!members.includes(selected)) selected = members[0];
  }
  const c = current(),
    n = c.counts.review;
  const changedCount = changes().length;
  $("ageValue").textContent = days + " days";
  $("budgetValue").textContent = money(budget);
  $("maxAge").value = days;
  $("budget").value = budget;
  $("tryText").textContent = days === 14 ? "Restore 30 days" : "Try 14 days";
  $("reset").hidden = days === 30 && budget === 75;
  $("runSummary").innerHTML =
    "<strong>" +
    n +
    " draft" +
    (n === 1 ? "" : "s") +
    " for review</strong>" +
    (changedCount ? '<span class="change-summary">' + changedCount + " changed</span>" : "");
  const lookup = c.counts.enrich;
  const pricing = lookup
    ? lookup + " sample lookup" + (lookup === 1 ? "" : "s") + " for up to " + money(c.cost)
    : "No lookups planned";
  $("mapFoot").innerHTML =
    icon("info") +
    "<span>" +
    pricing +
    ". Nothing spent.</span>" +
    (filter !== "all" || spotlight || changedCount
      ? '<button class="flat" id="toggleChanges">' +
        (filter !== "all" || spotlight ? "Show all" : "See changes") +
        "</button>"
      : "");
  if ($("toggleChanges"))
    $("toggleChanges").onclick = () => {
      chooseFilter(filter !== "all" || spotlight ? "all" : "changes");
      $("filter").focus({ preventScroll: true });
    };
  $("method").textContent =
    days === 30 && budget === 75
      ? "Select a contact to read the draft or see why Gluely held it back."
      : changedCount
        ? changedCount === 1
          ? display(changes()[0]) + " is the only contact whose decision changed."
          : changedCount + " of 15 decisions changed. The previous campaign stays intact."
        : "The settings changed. The same contacts still qualify.";
  updateFilter();
  route(animate);
  renderDetails();
  syncCampaignLink();
}
function chooseFilter(key) {
  filter = key;
  spotlight = "";
  refresh();
  $("announcer").textContent =
    visibleContacts().length + (visibleContacts().length === 1 ? " contact in focus" : " contacts in focus");
}
function applyRules(age, cap, reset = false) {
  const before = current();
  days = age;
  budget = cap;
  const diff = order.filter((id) => before.rows[id][0] !== stateOf(id));
  if (reset) {
    selected = "alder";
    filter = "all";
    spotlight = "";
  } else if (diff.length) {
    selected = diff[0];
    spotlight = "";
    if (!visibleContacts().includes(selected)) filter = "all";
  }
  refresh(true);
  const summary = diff.length
    ? diff.map((id) => display(id) + " is now " + stateNames[stateOf(id)].toLowerCase()).join(". ")
    : "No contacts changed groups";
  $("announcer").textContent = summary + ". " + $("runSummary").innerText;
}

const reasons = {
  another_route_at_account: [
    "Use the introduction instead",
    "Lena may be able to introduce us to Alder’s Head of Sales. Hold this second contact so the team gets one approach.",
  ],
  needs_draft: [
    "Write the first draft",
    "The buyer and timing fit. Mention the job posting and ask whether a territory handoff checklist would help.",
  ],
  missing_verified_email: [
    "An email address is missing",
    "A lookup is allowed. Confirm the employer and email address before drafting.",
  ],
  over_enrichment_budget: [
    "The next lookup exceeds the budget",
    "A complete lookup could cost $0.50. The remaining budget cannot cover it.",
  ],
  check_route_permission: [
    "Check permission first",
    "The record does not confirm whether email is an approved way to reach this contact.",
  ],
  stale_signal: [
    "The hiring signal is too old",
    "Find a newer job post first.",
  ],
  blocked_id: [
    "This person opted out",
    "Keep this contact off outreach lists even if the role and timing fit.",
  ],
  customer: [
    "Already a customer",
    "Leave this company out of prospecting. Ask its account owner about any next steps.",
  ],
  outside_brief: [
    "Outside the target market",
    "This is a retail company. The campaign is for B2B software teams.",
  ],
  missing_evidence: [
    "The source is missing",
    "Find the original listing and its date before treating this observation as a reason to write.",
  ],
  number_needs_source: [
    "The growth claim has no source",
    "The product checklist and the hiring notice contain no evidence for a 73% revenue increase. Remove the claim.",
  ],
  recent_contact: [
    "Someone already reached out",
    "A teammate contacted this account six days before the review. Allow at least 14 days between approaches.",
  ],
};
const channel = { intro: "Introduction via Lena", direct: "Direct message", email: "Email draft" };
function sourceBlock(r) {
  if (!r.source) return "";
  return (
    '<details class="source"><summary>' +
    icon("source") +
    "Source details" +
    icon("down", "chev") +
    "</summary><div>" +
    safe(r.source.replace("https://", "")) +
    "<br>Observed " +
    when(r.observed_on) +
    "<br>Reviewed " +
    when(D.previous.as_of) +
    "<br>" +
    safe(D.proof.source) +
    " — " +
    safe(D.proof.text) +
    "</div></details>"
  );
}
function reasonBody(id) {
  const r = D.roster[id],
    d = D.drafts[id],
    [action, reason] = current().rows[id];
  const evidence =
    '<section class="detail-block"><h3>Hiring signal</h3><p class="support">' +
    safe(r.signal) +
    "</p>" +
    '<p class="signal-date">' +
    when(r.observed_on) +
    " (" +
    r.age +
    " days old at review)</p>" +
    sourceBlock(r) +
    "</section>";
  if (action === "review") {
    const note =
      id === "alder"
        ? "Ask Lena before contacting Alder."
        : "Check the job post before sending.";
    return (
      '<section class="detail-block"><div class="detail-head"><h3>' +
      channel[d.route] +
      "</h3>" +
      '<button class="flat" data-copy="message" aria-label="Copy draft">' +
      icon("copy") +
      "Copy</button></div>" +
      '<blockquote class="detail-copy">' +
      safe(d.message) +
      "</blockquote></section>" +
      evidence +
      '<p class="next-step">' +
      note +
      "</p>"
    );
  }
  const [heading, body] = reasons[reason];
  const before = original.rows[id][0];
  const previous = {
    review: "Previously ready for review.",
    hold: "Previously on hold.",
    enrich: "Previously in the lookup plan.",
  };
  const change = changed(id) ? '<p class="proposed">' + previous[before] + "</p>" : "";
  let detail = '<section class="detail-block"><h3>' + heading + "</h3>" + change;
  if (reason === "stale_signal") {
    detail +=
      '<p class="detail-copy">The posting was ' +
      r.age +
      " days old at review. That’s " +
      (r.age - days) +
      (r.age - days === 1 ? " day" : " days") +
      " past the " +
      days +
      '-day cutoff.</p><p class="next-step">' +
      body +
      "</p>";
  } else if (reason === "over_enrichment_budget" || reason === "missing_verified_email") {
    detail +=
      '<p class="detail-copy">' +
      body +
      '</p><p class="support">' +
      money(current().cost) +
      " planned against " +
      money(budget) +
      " available.</p>";
  } else detail += '<p class="detail-copy">' + body + "</p>";
  detail += "</section>";
  if (action === "revise") {
    detail +=
      '<section class="detail-block"><h3>Rejected draft</h3><blockquote class="detail-copy rejected">' +
      safe(d.message).replace("increases revenue by 73%", "<mark>increases revenue by 73%</mark>") +
      "</blockquote>" +
      sourceBlock(r) +
      "</section>";
  } else if (reason === "over_enrichment_budget" || reason === "missing_verified_email") {
    detail +=
      '<section class="detail-block"><h3>Cost per contact</h3>' +
      '<p class="tiny-cost"><span>Find a work address</span><strong>Up to $0.20</strong></p><p class="tiny-cost"><span>Verify a match</span><strong>Up to $0.30</strong></p>' +
      '<p class="support">Stop at the first verified match. No lookup has run.</p>' +
      sourceBlock(r) +
      "</section>";
  } else if (action !== "skip" && r.source) detail += evidence;
  if (id === "alder-alt")
    detail +=
      '<button class="flat inline-link follow-contact" data-follow="alder">View the introduction' +
      icon("right") +
      "</button>";
  if (action === "hold" && d && reason === "stale_signal")
    detail +=
      '<button class="btn outline compare-original" id="restoreSignal">' +
      icon("reset") +
      "Restore the 30-day window</button>";
  return detail;
}
function renderDetails() {
  const id = selected;
  const ids = spotlight ? rowsByGroup(groups.find((g) => g.id === spotlight)) : visibleContacts();
  $("prevRecord").disabled = $("nextRecord").disabled = ids.length < 2;
  $("phoneDetail").disabled = !id;
  if (!id) {
    $("inspectLabel").textContent = "Contact details";
    $("details").innerHTML =
      '<p class="detail-note">Details appear here when the filter includes a contact.</p>';
    $("phoneDetail").textContent = "No matching contacts";
    return;
  }
  const r = D.roster[id],
    action = stateOf(id),
    group = groupOf(action);
  const position = ids.indexOf(id) + 1 + " of " + ids.length;
  $("inspectLabel").textContent = "Contact " + position;
  $("details").innerHTML =
    '<div class="title-line"><div class="entity">' +
    logo(id) +
    "<div><h2>" +
    company(id) +
    "</h2><p>" +
    safe(r.role) +
    "</p></div></div>" +
    '<span class="state-text" style="' +
    groupStyle(group) +
    '">' +
    icon(group.icon) +
    stateNames[action] +
    "</span></div>" +
    reasonBody(id);
  $("phoneDetail").innerHTML =
    logo(id) +
    "<span>" +
    company(id) +
    "<small>" +
    (current().rows[id][1] === "stale_signal" ? r.age + " days old, on hold" : stateNames[action]) +
    "</small></span><b>" +
    (action === "review" ? "Read draft" : "See why") +
    "</b>" +
    icon("right");
  if ($("phoneInspector").open) $("phoneInspector").scrollTop = 0;
}
function openDetails() {
  if (!selected) return;
  $("phoneInspector").append($("detailBody"));
  if (!$("phoneInspector").open) $("phoneInspector").showModal();
  $("closeDetails").focus({ preventScroll: true });
}
function closeDetails() {
  if ($("phoneInspector").open) $("phoneInspector").close();
  $("desktopInspector").append($("detailBody"));
}
$("phoneInspector").addEventListener("close", () => {
  if (!$("phoneInspector").open) $("desktopInspector").append($("detailBody"));
});
$("phoneInspector").onclick = (e) => {
  const r = $("phoneInspector").getBoundingClientRect();
  if (e.target === $("phoneInspector") && (e.clientY < r.top || e.clientX < r.left || e.clientX > r.right))
    closeDetails();
};
phone.addEventListener("change", () => {
  if (!phone.matches) closeDetails();
});
$("phoneDetail").onclick = openDetails;
$("closeDetails").onclick = closeDetails;
$("prevRecord").onclick = () => stepRecord(-1);
$("nextRecord").onclick = () => stepRecord(1);
$("details").onclick = (e) => {
  const follow = e.target.closest("[data-follow]");
  if (follow) {
    filter = "all";
    spotlight = "";
    inspectContact(follow.dataset.follow);
    $("nextRecord").focus({ preventScroll: true });
  }
  if (e.target.closest("#restoreSignal")) {
    applyRules(30, budget);
    $("nextRecord").focus({ preventScroll: true });
  }
};
$("challenge").onclick = () => applyRules(days === 14 ? 30 : 14, budget);
$("reset").onclick = () => {
  applyRules(30, 75, true);
  $("challenge").focus({ preventScroll: true });
};
$("maxAge").onchange = (e) => applyRules(Number(e.target.value), budget);
$("budget").onchange = (e) => applyRules(days, Number(e.target.value));
$("filter").onchange = (e) => chooseFilter(e.target.value);
$("clearFilter").onclick = () => {
  chooseFilter("all");
  $("filter").focus({ preventScroll: true });
};

/* Campaign history and search use observations exported from the same runner. */
const historyRun = D.previous;
const evidenceDays = historyRun.window_days;
const eventFor = (id) => historyRun.events.find((e) => e.id === id);
const toWords = (xs) => (xs.length === 1 ? xs[0] : xs.slice(0, -1).join(", ") + " and " + xs.at(-1));
function eventStatus(event) {
  if (!event) return "Not logged";
  if (historyRun.pending.includes(event.id)) return "Pending";
  if (event.held_on) return "Meeting";
  return event.reply_on ? "Replied" : "No reply";
}
function eventPoint(date, start, kind) {
  const pos = (100 * dayDiff(start, date)) / evidenceDays;
  return '<span class="event-point ' + kind + '" style="left:' + pos + '%"></span>';
}
function addHistory() {
  const m = historyRun.metrics;
  const labels = [
    ["contacted", historyRun.contacted, historyRun.review_packet],
    ["fully tracked", historyRun.mature, historyRun.contacted],
    ["replied", m.reply.count, m.reply.of],
    ["met", m.held.count, m.held.of],
  ];
  $("outcomes").innerHTML = labels
    .map(
      ([label, count, total]) => "<span><strong>" + count + " of " + total + "</strong> " + label + "</span>"
    )
    .join("");
  const heading =
    '<div class="history-axis"><span>Account</span><span class="ticks"><span>Day 0</span><span>7</span><span>14</span></span><span>Outcome</span></div>';
  $("timeline").innerHTML =
    heading +
    historyRun.contacts
      .map((r) => {
        const e = eventFor(r.id);
        let elapsed = 0,
          markers = "";
        if (e) {
          elapsed = Math.min(100, (100 * dayDiff(e.contacted_on, e.tracked_through)) / evidenceDays);
          if (e.reply_on) markers += eventPoint(e.reply_on, e.contacted_on, "reply");
          if (e.held_on) markers += eventPoint(e.held_on, e.contacted_on, "held");
        }
        const label = eventStatus(e);
        return (
          '<button class="history-row" data-account="' +
          r.id +
          '"><span>' +
          titleCase(r.id) +
          "</span>" +
          '<span class="event-track" aria-hidden="true"><i style="width:' +
          elapsed +
          '%"></i>' +
          markers +
          "</span><span>" +
          label +
          "</span></button>"
        );
      })
      .join("");
  $("chartKey").innerHTML =
    '<span><i class="line-key"></i>Tracked</span><span><i class="reply"></i>Reply</span><span><i class="held"></i>Meeting held</span>';
  $$(".history-row").forEach((row) => (row.onclick = () => showHistory(row.dataset.account, true)));
  showHistory("estuary");
}
function scrollToSource(panel) {
  if (phone.matches) panel.scrollIntoView({ block: "start", behavior: "instant" });
}
function showHistory(id, move = false) {
  const r = historyRun.contacts.find((p) => p.id === id),
    e = eventFor(id);
  const known = e && dayDiff(e.contacted_on, e.tracked_through) >= evidenceDays;
  $$(".history-row").forEach((row) => row.setAttribute("aria-pressed", row.dataset.account === id));
  const stats = [["Channel", r.route === "email" ? "Email" : "Direct message"]];
  if (e) {
    stats.push(["Contacted", when(e.contacted_on)], ["Replied", e.reply_on ? when(e.reply_on) : "No reply"]);
    if (e.held_on) stats.push(["Meeting held", when(e.held_on)]);
    stats.push([
      "Observed",
      Math.min(evidenceDays, dayDiff(e.contacted_on, e.tracked_through)) + " of " + evidenceDays + " days",
    ]);
  }
  let info;
  if (!e)
    info =
      "No one logged an outreach date. Ask the owner whether the message went out. This record stays out of the reply and meeting rates.";
  else if (!known)
    info =
      "The hiring signal was six days old at handoff and " +
      dayDiff(r.observed_on, e.contacted_on) +
      " days old at contact. That exceeds the original 30-day rule. The response window closes on " +
      when(historyRun.due_dates[id]) +
      ".";
  else if (e.held_on)
    info =
      "This contact replied and held a meeting within 14 days. This is the only recorded meeting among the four fully tracked contacts.";
  else if (e.reply_on)
    info =
      "The contact replied, but no meeting was recorded in the 14-day window. This counts as a reply only.";
  else
    info =
      "The owner tracked the full 14 days. This contact counts toward the four completed records, even with no reply.";
  const pane = $("resultEvidence");
  pane.innerHTML =
    "<h2>" +
    titleCase(id) +
    "</h2><p>" +
    info +
    "</p><dl>" +
    stats.map(([a, b]) => "<div><dt>" + a + "</dt><dd>" + b + "</dd></div>").join("") +
    "</dl>" +
    '<h3>Before the next campaign</h3><p class="support">Check the signal again at the moment of contact. We need eight fully tracked contacts to evaluate the play. This campaign started with six. Collect more results before choosing a cutoff.</p>' +
    '<button class="flat inline-link back-list" data-scroll="results">' +
    icon("return") +
    "Back to contacts</button>";
  if (move) scrollToSource(pane);
}
const seo = D.search.seo.pages;
const geo = D.search.geo.groups[0];
function searchExample() {
  const headings =
    '<div class="search-line table-heading"><span>Page</span><span title="Impressions">Impressions</span><span>Clicks</span><span>CTR</span></div>';
  $("organic").innerHTML =
    headings +
    seo
      .map((page, i) => {
        const label = page.url.split("harborline.example")[1];
        return (
          '<button data-page="' +
          i +
          '" class="search-line"><span>' +
          label +
          "</span><span>" +
          page.impressions.toLocaleString("en-US") +
          "</span><span>" +
          page.clicks +
          "</span><span>" +
          page.ctr.toFixed(1) +
          "%</span></button>"
        );
      })
      .join("");
  $("query").textContent = geo.question;
  const yes = (v) => (v === null ? "Unknown" : v ? "Yes" : "No");
  const captions =
    '<div class="answer-line table-heading"><span>Saved answer</span><span>Mention</span><span>Citation</span></div>';
  $("answers").innerHTML =
    captions +
    geo.runs
      .map((r, i) => {
        const capture = D.search.samples.find((c) => c.run_id === r.id);
        return (
          '<button class="answer-line" data-answer="' +
          i +
          '"><span>' +
          safe(capture.answer) +
          '</span><span class="' +
          (r.mentioned ? "yes" : "") +
          '">' +
          yes(r.mentioned) +
          '</span><span class="' +
          (r.cited ? "yes" : "") +
          '">' +
          yes(r.cited) +
          "</span></button>"
        );
      })
      .join("") +
    '<p class="fineprint">Harborline appears in ' +
    geo.mentions.count +
    " of " +
    geo.mentions.of +
    " answers. Of the " +
    geo.citations.of +
    " with citation data, " +
    geo.citations.count +
    " links to Harborline.</p>";
  $$("[data-page]").forEach((b) => (b.onclick = () => openSource("page", Number(b.dataset.page), true)));
  $$("[data-answer]").forEach(
    (b) => (b.onclick = () => openSource("answer", Number(b.dataset.answer), true))
  );
  openSource("page", 0);
}
function openSource(type, i, move = false) {
  $$("[data-page],[data-answer]").forEach((b) =>
    b.setAttribute("aria-pressed", b.dataset[type] === String(i))
  );
  const pane = $("searchEvidence");
  if (type === "page") {
    const p = seo[i],
      label = p.url.replace("https://", "");
    const inspected = p.url === D.search.inspect.page;
    const peer = p.other_pages
      ? "One page in the same position range had a " +
        p.peer_ctr.toFixed(1) +
        "% click-through rate. Compare the search terms and devices before changing the page."
      : "No other page in this sample shares the same position range.";
    pane.innerHTML =
      "<h2>" +
      safe(label) +
      "</h2><p>Average position was " +
      p.position +
      ". " +
      peer +
      "</p>" +
      (inspected
        ? '<h3>Check whether indexing is intended</h3><pre class="snippet">&lt;meta name="robots" content="noindex"&gt;</pre><p class="support">The saved HTML includes this instruction. The earlier clicks might come from a different period. Verify the current page before changing it.</p>'
        : '<h3>Next check</h3><p class="support">Review the highest-volume queries. This export contains performance data only. There is no saved HTML for this page.</p>') +
      '<h3>A page edit to test</h3><p class="support">A worked example could show who takes over an open deal, what the new owner needs and when to follow up.</p>';
  } else {
    const r = geo.runs[i],
      capture = D.search.samples.find((c) => c.run_id === r.id);
    const detail = r.cited
      ? "The response names Harborline and links to the checklist."
      : r.cited === null
        ? "Citation data is missing. Count the response for mentions only."
        : r.mentioned
          ? "The answer names Harborline but links to another site. Only the mention counts."
          : "The answer neither names Harborline nor links to the site.";
    const links = r.cited === null ? "Unknown" : r.all_urls.join(", ").replace("https://", "") || "No links";
    pane.innerHTML =
      "<h2>“" +
      safe(capture.answer) +
      "”</h2><p>" +
      detail +
      "</p>" +
      "<dl><div><dt>Answer</dt><dd>" +
      (i + 1) +
      " of " +
      geo.runs.length +
      "</dd></div><div><dt>Source</dt><dd>" +
      safe(links) +
      "</dd></div><div><dt>Captured</dt><dd>" +
      when(r.date) +
      "</dd></div><div><dt>Model</dt><dd>" +
      safe(geo.model) +
      "</dd></div></dl>" +
      '<h3>Repeat the comparison</h3><p class="support">Use the same question, model, region and search mode. Count mentions and cited sources separately.</p>';
  }
  pane.insertAdjacentHTML(
    "beforeend",
    '<button class="flat inline-link back-list" data-scroll="search">' +
      icon("return") +
      "Back to search data</button>"
  );
  if (move) scrollToSource(pane);
}
document.addEventListener("click", (e) => {
  const b = e.target.closest("[data-scroll]");
  if (b) $(b.dataset.scroll).scrollIntoView({ block: "start" });
});
addHistory();
searchExample();

let noticeTimer;
function notify(msg) {
  clearTimeout(noticeTimer);
  const el = $("notice");
  ($("phoneInspector").open ? $("phoneInspector") : document.body).append(el);
  el.textContent = msg;
  el.hidden = false;
  noticeTimer = setTimeout(() => (el.hidden = true), 2100);
}
function getCopyText(id) {
  if (id === "message") return stateOf(selected) === "review" ? D.drafts[selected]?.message : "";
  if (id === "turnLink") return "https://ycanerden.github.io/gluely-gtm/" + demoURL();
  if (id === "prompt") return brief();
  if (id === "link") return "https://ycanerden.github.io/gluely-gtm/" + campaignHash();
  return $(id)?.textContent;
}
async function copyText(id, button) {
  const value = getCopyText(id);
  if (!value) return;
  let copied = false;
  try {
    await navigator.clipboard.writeText(value);
    copied = true;
  } catch {
    const field = document.createElement("textarea");
    field.value = value;
    field.className = "hidden-copy";
    field.setAttribute("readonly", "");
    const container = $("phoneInspector").open ? $("phoneInspector") : document.body;
    container.append(field);
    field.focus({ preventScroll: true });
    field.select();
    try {
      copied = document.execCommand("copy");
    } catch {}
    field.remove();
    button.focus({ preventScroll: true });
  }
  if (!copied) {
    const text = window.prompt("Select and copy this text", value);
    if (text === null) notify("Copy cancelled");
    return;
  }
  const glyph = button.querySelector(".ico");
  if (glyph) glyph.outerHTML = icon("check");
  clearTimeout(button._timer);
  button._timer = setTimeout(() => {
    if (button.isConnected && button.querySelector(".ico"))
      button.querySelector(".ico").outerHTML = icon(id === "link" || id === "turnLink" ? "link" : "copy");
  }, 1700);
  notify(
    {
      link: "Campaign link copied",
      message: "Draft copied",
      turnPrompt: "Prompt copied",
      practiceInstall: "Install command copied",
      turnLink: "Step link copied",
      ownPrompt: "Starter prompt copied",
      prompt: "Campaign prompt copied",
      installCode: "Install command copied",
      userCode: "First request copied",
      demoCode: "Demo command copied",
    }[id]
  );
}
document.addEventListener("click", (e) => {
  const button = e.target.closest("[data-copy]");
  if (button) copyText(button.dataset.copy, button);
});
const installers = {
  project: [
    "Run in your project folder",
    'npx skills add ycanerden/gluely-gtm --skill "*"',
    "Use the Gluely gtm skill.",
    "With Node.js installed, run this command. Choose your assistant and select Project. Check all 13 skills. You can skip the optional find-skills offer.",
  ],
  codex: [
    "Install in a terminal",
    "codex plugin marketplace add ycanerden/gluely-gtm && codex plugin add gluely-gtm@gluely-plays",
    "$gtm",
    "This adds the Gluely marketplace to your Codex CLI profile. Open the skill picker and look for gtm.",
  ],
  claude: [
    "Install in Claude Code",
    "/plugin install ycanerden/gluely-gtm",
    "/gluely-gtm:gtm",
    "Paste this into Claude Code and review the plugin. Claude adds the plugin name to each skill.",
  ],
  cursor: [
    "Install in Cursor chat",
    "/add-plugin https://github.com/ycanerden/gluely-gtm",
    "/gtm",
    "Use an editor build with GitHub plugin import. If it only lists store plugins, use the Project tab.",
  ],
  grok: [
    "Install in a terminal",
    "grok plugin install ycanerden/gluely-gtm",
    "Use the Gluely gtm skill.",
    "Review the Grok Build trust prompt. If Grok already finds the Claude Code skills, use the copy you have.",
  ],
};
function chooseHost(host) {
  $$("[data-host]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.host === host));
  const [label, command, trigger, hint] = installers[host];
  $("practiceLink").href = host === "claude" ? "#demo/claude-plugin/brief" : host === "codex" ? "#demo/codex/brief" : "#demo";
  $("hostHint").textContent = hint;
  $("installLabel").textContent = label;
  $("installCode").textContent = command;
  $("userCode").textContent =
    trigger +
    " Run the fictional demo. Show the strongest intro, what you held back and what changes if we use a 14-day cutoff.";
}
// Practice is a replay. Only a user's local assistant executes the commands.
const lab = D.practice;
const pilot = lab.handoff;
const pair = pilot.packet;
const steps = [
  {
    key: "brief", label: "Brief", next: "Qualify leads",
    prompt: "Start Harborline’s practice pilot in gtm-lab. We have a territory handoff checklist for B2B software teams hiring in a second region. Who should we target? How will we measure it?",
    reply: `<p>I’d start with <strong>Sales Ops and Heads of Sales</strong> at companies that posted a role in the last 30 days. Ask for a warm introduction first.</p>
      <p>Offer the checklist and ask if they want a copy. Track <strong>meetings held within 14 days</strong> of first contact. Review once eight contacts have the full window.</p>
      <p>I saved the brief. The roster is empty. You’ll find 15 sample leads and a draft for Maple in <code>gtm-lab/inputs</code>.</p>`,
    run: "practice --save gtm-lab",
    note: "Creates a new practice folder. If it already exists, stop and choose a fresh project.",
    file: "brief.json", caption: "gtm-lab/campaigns/pilot", data: lab.brief,
    preview: fields([["Offer", "Territory handoff checklist"], ["Buyers", lab.brief.roles.join(" and ")],
      ["Signal", "Regional sales opening within 30 days"], ["First ask", lab.brief.ask],
      ["Goal", "Meeting held within 14 days"], ["Review after", lab.brief.review_after + " tracked contacts"]]),
    tip: "Next, check who qualifies."
  },
  {
    key: "audience", label: "Audience", next: "Write drafts",
    prompt: "Import the 15 leads from gtm-lab/inputs/leads.csv into the practice pilot. Prefer warm intros and cap lookup estimates at $0.75. Who qualifies? Don’t buy any data.",
    reply: `<p><strong>${lab.counts.draft} of 15 qualify for drafts.</strong> Start with Alder via Lena, then Birch, Cedar, Linden and Maple. I held the second route to Alder to avoid contacting the same team twice.</p>
      <p>One lookup for Dune would cost up to <strong>${money(lab.cost.planned_max_cents)}</strong>. Adding Elm would bring it to $1.00, over your limit. I spent $0.</p>
      <p>I held ${lab.counts.hold} contacts and excluded ${lab.counts.skip}, including Heath, who opted out. Even with Dune, this list falls short of the eight-contact checkpoint.</p>`,
    run: "-w gtm-lab check pilot", note: "First copy the sample leads into the empty pilot audience. Check the routes, duplicates and suppression decisions.",
    file: "audience.csv", caption: "15 fictional contacts · First 5 rows", data: lab.leads,
    preview: `<div class="leads">${lab.lead_ids.slice(0,5).map(id => D.roster[id]).map(r =>
      `<div>${logo(r.id)}<span><b>${safe(r.domain)}</b><small>${safe(r.role)}</small></span><span>${r.via ? "Via "+safe(r.via) : safe(r.route)} </span></div>`).join("")}</div>`,
    tip: "One person per account."
  },
  {
    key: "drafts", label: "Drafts", next: "Test a cutoff",
    prompt: "Draft a warm intro request to Lena for Alder and short messages for Birch and Cedar. Check those plus my draft in gtm-lab/inputs/maple.json. Flag claims we can’t prove.",
    reply: `<p><strong>${lab.before.length} drafts passed the initial checks</strong> for Alder, Birch and Cedar. Here’s the warm intro request.</p>
      <blockquote>${safe(D.drafts.alder.message)}</blockquote>
      <p>I flagged Maple’s draft for revision. It promises <strong>73% revenue growth</strong>, but the checklist only covers owners, open deals and next steps. Linden still needs copy.</p>`,
    run: "-w gtm-lab check pilot", note: "Write three drafts and add the supplied Maple draft to drafts.json. Compare each draft with its account source and the product proof.",
    file: "drafts.json", caption: "4 sample drafts · Select one to read", data: D.drafts,
    preview: Object.entries(D.drafts).map(([id, d]) =>
      `<details class="file-draft" ${id==="cedar"?"open":""}><summary>${logo(id)}${safe(company(id))}<small>${lab.before.includes(id) ? "For review" : "Revise"}</small>${icon("down")}</summary><p>${safe(d.message)}</p></details>`).join(""),
    tip: "Leave out the unproven claim.", map: "30/75/maple", inspect: "Check Maple’s evidence"
  },
  {
    key: "cutoff", label: "Cutoff", next: "Prepare handoff",
    prompt: "Tighten the hiring window from 30 days to 14 for this practice pilot only. Recheck the list and show me exactly who moves. Keep the lookup cap unchanged.",
    reply: `<p><strong>Only Birch moved.</strong> The job post is ${D.roster.birch.age} days old, nine days outside your new window. I put that draft on hold.</p>
      <p>That leaves <strong>Alder via Lena</strong> and <strong>Cedar by email</strong> for review. The proposed lookup still costs at most ${money(lab.cost.planned_max_cents)}. Nothing spent.</p>
      <p>I changed the pilot brief only. Future campaigns keep their own rules.</p>`,
    run: "-w gtm-lab check pilot", note: "Compare checks before and after changing only signal_days in the pilot brief to 14. Keep the outcome window unchanged.",
    file: "brief.json", caption: "Pilot only · 1 field changed", data: {...lab.brief, signal_days: pilot.signal_days},
    preview: `<div class="change"><code>− "signal_days": 30</code><code>+ "signal_days": 14</code></div>` +
      fields([["Birch", "For review → On hold"], ["Hiring signal", when(D.roster.birch.observed_on)], ["Review date", when(pilot.as_of)], ["Drafts for review", lab.before.length+" → "+pair.length]]),
    tip: "Keep both remaining drafts for review.", map:"14/75/birch", inspect:"See all 15 decisions"
  },
  {
    key: "handoff", label: "Handoff",
    prompt: "Prepare a local handoff for just Alder and Cedar in the practice pilot. I’ll own replies. Recheck both drafts, stop if eligibility changes, and show me the file. Don’t send anything.",
    reply: `<p><strong>${pair.length} drafts ready for your review.</strong> I saved both messages and rechecked their eligibility. ${lab.sent} sent, $0 spent.</p>
      <p class="path-name"><code>gtm-lab/campaigns/pilot/handoff.json</code></p>
      <p>Ask Lena about Alder first. For Cedar, confirm permission and the job post before using the email. You own replies. Stop if either contact opts out or the evidence changes.</p>
      <p>This is a small pilot. Log actual contacts in <code>outcomes.csv</code> and check meetings after 14 days. Two contacts can’t reach the planned eight.</p>`,
    run: "-w gtm-lab check pilot\n-w gtm-lab handoff pilot --expect <revision>\n-w gtm-lab recheck pilot",
    note: "Read the current check and confirm the exact pair before using its revision. The local packet is frozen. The download is a sample excerpt for reading only.",
    file: "handoff.json", caption: "Review copy · Excerpt from the local file", data: pilot,
    preview: pair.map(row => `<div class="outgoing"><h3>${logo(row.id)}${safe(company(row.id))} <small>${row.via ? "Via "+safe(row.via) : "Email"}</small></h3><p>${safe(row.message)}</p></div>`).join(""),
    tip: "Review both messages before sending.", map:"14/75/alder", inspect:"See all 15 decisions"
  }
];
function fields(rows) {
  return '<dl class="file-fields">' + rows.map(([k,v])=>`<div><dt>${safe(k)}</dt><dd>${safe(v)}</dd></div>`).join("") + "</dl>";
}

let currentStep = 0, agent = "claude";
function demoURL(index=currentStep, host=agent) {
  const name = host === "claude" && $("pluginPrefix").checked ? "claude-plugin" : host;
  return "#demo/" + name + "/" + steps[index].key;
}
function rawMode(value) {
  $("showRaw").setAttribute("aria-pressed", value);
  $("showRaw").textContent = value ? "Preview" : "Raw";
  $("rawFile").hidden = !value;
  $("formatted").hidden = value;
}
$("showRaw").onclick = () => rawMode($("rawFile").hidden);
$("downloadReview").onclick = $("saveFile").onclick = () => {
  const a = document.createElement("a");
  a.download = steps[currentStep].file === "handoff.json" ? "handoff-excerpt.json" : steps[currentStep].file;
  a.href = URL.createObjectURL(new Blob([$("rawFile").textContent], {type:a.download.endsWith(".csv")?"text/csv":"application/json"}));
  a.click();
  const url = a.href;
  setTimeout(()=>URL.revokeObjectURL(url), 10000);
};
$("pluginPrefix").onchange = () => {
  renderTurn();
  replaceLink(demoURL());
};
function renderTurn() {
  const step = steps[currentStep];
  const codex = agent === "codex";
  const name = codex ? "Codex" : "Claude Code";
  const plugin = !codex && $("pluginPrefix").checked;
  const trigger = codex ? "$gtm" : plugin ? "/gluely-gtm:gtm" : "/gtm";
  $("practiceInstall").textContent = installers.project[1];
  $("setupLabel").textContent = "Run it yourself in " + name;
  $("practiceHelp").textContent = "Choose "+name+" and Project. Open a new session in that folder and paste the prompts in order. Use Gluely 0.2.0 or later.";
  $("pluginLabel").hidden = codex;
  $("pickClaude").href = demoURL(currentStep, "claude");
  $("pickCodex").href = demoURL(currentStep, "codex");
  $("pickClaude").setAttribute("aria-current", !codex);
  $("pickCodex").setAttribute("aria-current", codex);
  if ($("turns").children.length === 0) $("turns").innerHTML = steps.map((s,i)=>`<a href="${demoURL(i)}" ${i===currentStep?'aria-current="step"':""}><span>${i+1}</span>${s.label}</a>`).join("");
  Array.from($("turns").children).forEach((a,i) => {
    a.href = demoURL(i);
    if (i === currentStep) a.setAttribute("aria-current","step");
    else a.removeAttribute("aria-current");
  });
  $("turnPrompt").innerHTML = "<b>" + trigger + "</b> " + safe(step.prompt);
  $("replyLabel").textContent = name + " replies";
  $("turnReply").innerHTML = step.reply;
  $("ownPrompt").textContent = trigger+" Start a new campaign from product.md and approved-leads.csv. Target sales teams expanding into a second region. Show me the brief, missing evidence and permission checks before drafting. Estimate costs only. Wait for my review before making a local handoff. No sends or purchases.";
  $("behind").open = false;
  const runner = plugin ? "python3 <installed-gtm-skill>/scripts/gtm.py " :
    "python3 " + (codex ? ".agents" : ".claude") + "/skills/gtm/scripts/gtm.py ";
  $("commands").innerHTML = "<p>"+safe(step.note)+"</p><pre>"+safe(step.run.split("\n").map(line=>runner+line).join("\n"))+"</pre>";
  $("filename").textContent = step.file;
  $("fileCaption").textContent = step.caption;
  $("rawFile").textContent = typeof step.data === "string" ? step.data : JSON.stringify(step.data,null,2)+"\n";
  $("formatted").innerHTML = step.preview;
  $("fileNote").textContent = step.tip;
  rawMode(false);
  $("inspectMap").hidden = !step.map;
  if (step.map) $("inspectMap").href = "#wave/"+step.map;
  $("inspectMap").innerHTML = (step.inspect || "") + icon("right");
  $("downloadReview").hidden = !!step.next;
  $("nextTurn").hidden = !step.next;
  if (step.next) {
    $("nextTurn").href = demoURL(currentStep+1);
    $("nextTurn").innerHTML = step.next + icon("right");
  }
  $("prevTurn").href = currentStep ? demoURL(currentStep-1) : demoURL(0);
  $("prevTurn").hidden = currentStep===0;
  $("prevTurn").innerHTML = icon("left") + steps[Math.max(0,currentStep-1)].label;
  document.querySelector('[data-view="demo"]').href = demoURL();
  $("backDemo").href = demoURL();
  $("announcer").textContent = name + ", step " + (currentStep+1) + " of 5, " + step.label;
}

function followLink(event) {
  clearTimeout(pendingLink);
  const [page, host, cap, person, focus] = location.hash.slice(1).split("/");
  const screen = page === "install" ? "try" : ["wave", "results", "search"].includes(page) ? page : "demo";
  closeDetails();
  $$(".view").forEach((s) => (s.hidden = s.id !== screen));
  $$("[data-view]").forEach((b) =>
    b.dataset.view === screen ? b.setAttribute("aria-current", "page") : b.removeAttribute("aria-current")
  );
  if (screen === "wave" && ["7", "14", "30"].includes(host) && ["0", "75", "100"].includes(cap)) {
    days = Number(host);
    budget = Number(cap);
    filter = ["changes", ...Object.keys(stateNames)].includes(focus) ? focus : "all";
    spotlight = groups.find((g) => focus === "group-" + g.id)?.id || "";
    selected = order.includes(person) ? person : "alder";
    refresh();
  } else if (screen === "wave") {
    refresh();
  }
  if (screen === "demo") {
    agent = host === "codex" ? "codex" : "claude";
    if (agent === "claude") $("pluginPrefix").checked = host === "claude-plugin";
    currentStep = Math.max(0, steps.findIndex(step => step.key === cap));
    const wasAdvance = document.activeElement?.closest(".advance");
    renderTurn();
    if (wasAdvance) $("turns").querySelector("[aria-current]").focus({ preventScroll: true });
  }
  if (screen === "try") chooseHost(Object.prototype.hasOwnProperty.call(installers, host) ? host : "project");
  document.title =
    { demo: "Ship an outbound campaign", wave: "Campaign demo", try: "Install", results: "Campaign results", search: "Search visibility" }[
      screen
    ] + " — Gluely GTM";
  const [previousPage, , previousTurn = "brief"] = event?.oldURL ? new URL(event.oldURL).hash.split("/") : [];
  const switchingStep = screen === "demo" && ["", "#demo"].includes(previousPage) && previousTurn !== (cap || "brief");
  if (switchingStep && matchMedia("(max-width: 899px)").matches) {
    $("turns").scrollIntoView({block:"start"});
  } else window.scrollTo(0, 0);
}
$$("[data-host]").forEach(
  (b) =>
    (b.onclick = () => {
      chooseHost(b.dataset.host);
      replaceLink("#install/" + b.dataset.host);
    })
);
document.querySelector(".skip").onclick = (e) => {
  e.preventDefault();
  $("content").focus();
};
window.addEventListener("hashchange", followLink);
$("reviewReplay").onclick = () => {
  location.hash = "wave/14/75/birch";
};
prepareMap();
followLink();
