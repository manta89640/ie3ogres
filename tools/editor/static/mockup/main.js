// In-game mockup panel beside the Players, Hissatsu and Teams forms; redraws on every edit.

import { Screen, WIDTH, HEIGHT } from "./screen.js";
import { playerScreens } from "./player.js";
import { commandScreens } from "./hissatsu.js";
import { teamScreens } from "./team.js";

const SCREENS = { players: playerScreens, commands: commandScreens, teams: teamScreens };
const prefs = Object.assign({ open: true, scale: 2, layout: "stack", view: {}, level: 50 }, JSON.parse(localStorage.getItem("ie3-mockup") || "{}"));
const savePrefs = () => localStorage.setItem("ie3-mockup", JSON.stringify(prefs));

let pane, canvases, viewSelect, levelInput, note, drawn = { top: null, bottom: null };
let pending = false, drawing = Promise.resolve();

function make(tag, attrs = {}, ...children) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k.startsWith("on")) node.addEventListener(k.slice(2), v);
    else node.setAttribute(k, v);
  }
  node.append(...children);
  return node;
}

function buildPane() {
  document.head.append(make("link", { rel: "stylesheet", href: "mockup/mockup.css" }));
  canvases = { top: make("canvas", { width: WIDTH, height: HEIGHT, title: "Top screen" }),
    bottom: make("canvas", { width: WIDTH, height: HEIGHT, title: "Bottom screen" }) };
  viewSelect = make("select", { onchange: () => { prefs.view[S.tab] = viewSelect.value; savePrefs(); schedule(); } });
  levelInput = make("input", { type: "number", min: 1, max: 99, title: "Level the stats are shown at", class: "mockup-level",
    onchange: () => { prefs.level = Math.max(1, Math.min(99, Number(levelInput.value) || 1)); levelInput.value = prefs.level; savePrefs(); schedule(); } });
  levelInput.value = prefs.level;
  const scale = make("select", { title: "Pixel scale", onchange: () => { prefs.scale = Number(scale.value); savePrefs(); applyPrefs(); } },
    ...[1, 2, 3, 4].map(n => make("option", { value: n }, `${n}x`)));
  scale.value = prefs.scale;
  const layout = make("select", { title: "Screen layout", onchange: () => { prefs.layout = layout.value; savePrefs(); applyPrefs(); } },
    make("option", { value: "stack" }, "Top / bottom"), make("option", { value: "side" }, "Side by side"),
    make("option", { value: "top" }, "Top only"), make("option", { value: "bottom" }, "Bottom only"));
  layout.value = prefs.layout;
  const toggle = make("button", { class: "mockup-toggle", title: "Show or hide the in-game mockup", onclick: () => { prefs.open = !prefs.open; savePrefs(); applyPrefs(); schedule(); } }, "DS");
  note = make("div", { class: "mockup-note" });
  const screens = make("div", { class: "mockup-screens" },
    make("div", { class: "mockup-screen top" }, canvases.top), make("div", { class: "mockup-screen bottom" }, canvases.bottom));
  pane = make("aside", { id: "mockup-pane" },
    make("div", { class: "mockup-bar" }, toggle, make("span", { class: "mockup-title" }, "In-game mockup"), viewSelect,
      make("label", { class: "mockup-level-label" }, "Lv", levelInput), scale, layout),
    screens, note);
  for (const [name, canvas] of Object.entries(canvases)) {
    canvas.addEventListener("click", e => clickScreen(name, e));
    canvas.addEventListener("mousemove", e => hoverScreen(name, e));
  }
  document.querySelector("main").append(pane);
  applyPrefs();
}

function applyPrefs() {
  pane.classList.toggle("closed", !prefs.open);
  pane.dataset.layout = prefs.layout;
  for (const canvas of Object.values(canvases)) {
    canvas.style.width = `${WIDTH * prefs.scale}px`;
    canvas.style.height = `${HEIGHT * prefs.scale}px`;
  }
}

function canvasPoint(name, e) {
  const rect = canvases[name].getBoundingClientRect();
  return [Math.floor((e.clientX - rect.left) * WIDTH / rect.width), Math.floor((e.clientY - rect.top) * HEIGHT / rect.height)];
}

function hoverScreen(name, e) {
  const region = drawn[name]?.regionAt(...canvasPoint(name, e));
  canvases[name].style.cursor = region ? "pointer" : "";
  canvases[name].title = region ? `${region.label} (click to edit)` : name === "top" ? "Top screen" : "Bottom screen";
}

function clickScreen(name, e) {
  const region = drawn[name]?.regionAt(...canvasPoint(name, e));
  if (region) focusField(region.target);
}

// Fields carry no ids, so match them by the label text that app.js renders from the field specs.
export function focusField(target) {
  if (typeof target === "function") { target(); return; }
  const specs = [...(S.meta.playerFields || []), ...(S.meta.playerLearnFields || []), ...(S.meta.commandFields || []), ...(S.meta.teamFields || [])];
  const spec = specs.find(f => f.key === target);
  const detail = document.querySelector("#detail");
  let input = null;
  if (spec) {
    for (const field of detail.querySelectorAll(".field")) {
      const label = field.querySelector("label");
      if (label && label.textContent.split(" (")[0] === spec.label) { input = field.querySelector("input, select, textarea"); break; }
    }
  }
  if (!input) return;
  input.scrollIntoView({ block: "center", behavior: "smooth" });
  input.focus({ preventScroll: true });
  const field = input.closest(".field") || input;
  field.classList.remove("mockup-flash");
  void field.offsetWidth;
  field.classList.add("mockup-flash");
}

function currentItem() {
  const tab = TABS[S.tab];
  if (!SCREENS[S.tab] || !tab || tab.noList) return null;
  return tab.items()[S.selected[S.tab]] || null;
}

function syncViews(list) {
  const want = list.map(v => v.id).join(",");
  if (viewSelect.dataset.views !== want) {
    viewSelect.replaceChildren(...list.map(v => make("option", { value: v.id }, v.label)));
    viewSelect.dataset.views = want;
  }
  const chosen = list.find(v => v.id === prefs.view[S.tab]) || list[0];
  viewSelect.value = chosen.id;
  viewSelect.style.display = list.length > 1 ? "" : "none";
  return chosen;
}

async function draw() {
  const list = SCREENS[S.tab];
  pane.style.display = list && list.length ? "" : "none";
  if (!list || !list.length || !prefs.open) return;
  const view = syncViews(list);
  const item = currentItem();
  levelInput.parentNode.style.display = view.usesLevel ? "" : "none";
  const top = new Screen(), bottom = new Screen();
  try {
    note.textContent = item ? (await view.draw(top, bottom, item, { level: prefs.level })) || "" : "Select an entry.";
  } catch (error) {
    note.textContent = `Mockup error: ${error.message}`;
    console.error(error);
  }
  top.paint(canvases.top);
  bottom.paint(canvases.bottom);
  drawn = { top, bottom };
}

export function schedule() {
  if (pending) return;
  pending = true;
  requestAnimationFrame(() => {
    pending = false;
    drawing = drawing.then(draw);
  });
}

function hook(name) {
  const original = window[name];
  window[name] = function (...args) {
    const result = original.apply(this, args);
    schedule();
    return result;
  };
}

buildPane();
hook("renderDetail");
hook("markDirty");
