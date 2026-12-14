/* Claude Chemistry UI. Vanilla JS, no build step, no network beyond the local server. */
"use strict";

const BOOT = window.CC_BOOT || { token: "", engine: "" };
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const el = (tag, cls, html) => {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (html != null) e.innerHTML = html;
  return e;
};
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

const ICON = {
  chev: '<svg class="chev" viewBox="0 0 16 16"><path d="M6 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  think: '<svg class="ico" viewBox="0 0 16 16"><path d="M8 1.8a4.4 4.4 0 0 0-2.6 8v1.6h5.2V9.8A4.4 4.4 0 0 0 8 1.8zM6 13.4h4M6.6 15h2.8" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  tool: '<svg class="ico" viewBox="0 0 16 16"><path d="M10.2 2.2a3.3 3.3 0 0 0-3.9 4.4L2.2 10.7a1.3 1.3 0 0 0 1.9 1.9l4.1-4.1a3.3 3.3 0 0 0 4.4-3.9l-2 2-1.8-.5-.5-1.8z" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/></svg>',
  ok: '<svg viewBox="0 0 16 16"><path d="M3.5 8.5l3 3 6-6.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  err: '<svg viewBox="0 0 16 16"><path d="M4.5 4.5l7 7M11.5 4.5l-7 7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
  open: '<svg viewBox="0 0 16 16"><path d="M9 2.5h4.5V7M13.5 2.5L7.5 8.5M12 10v3.5H2.5V4H6" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  copy: '<svg viewBox="0 0 16 16"><rect x="5" y="5" width="8.5" height="8.5" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M3 10.5V3.8C3 3.3 3.3 3 3.8 3h6.7" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>',
};

/* ---------------- markdown ---------------- */
if (window.marked) {
  marked.use({
    gfm: true,
    breaks: false,
    mangle: false,
    headerIds: false,
    renderer: {
      html(html) { return esc(html); },
      link(href, title, text) {
        if (!/^(https?:|mailto:|#)/i.test(href || "")) return text;
        return `<a href="${esc(href)}" target="_blank" rel="noopener noreferrer"${title ? ` title="${esc(title)}"` : ""}>${text}</a>`;
      },
      image(href, title, text) { return esc(text || ""); },
    },
  });
}
const md = (s) => (window.marked ? marked.parse(s || "") : `<p>${esc(s)}</p>`);

/* ---------------- state ---------------- */
const S = {
  ws: null,
  current: null,         // session id shown
  adopting: false,       // first send of a not-yet-created session
  running: new Set(),    // session ids with a turn in flight
  turn: null,            // live Turn for the current session
  pending: [],           // attachments in the composer
  structures: [],        // structure artifacts in the current session
  spectra: [],           // processed-spectrum plots in the current session
  sessions: [],
  renderReq: 0,
  renderWait: new Map(),
};

/* ---------------- websocket ---------------- */
let backoff = 300;
function connect() {
  const ws = new WebSocket(`ws://${location.host}/ws?token=${encodeURIComponent(BOOT.token)}`);
  S.ws = ws;
  ws.onopen = () => {
    backoff = 300;
    $("#conn-dot").className = "dot on";
    send({ op: "hello" });
    if (S.current) send({ op: "load_session", id: S.current });
  };
  ws.onclose = () => {
    $("#conn-dot").className = "dot off";
    $("#engine-label").textContent = "disconnected, retrying…";
    setTimeout(connect, backoff);
    backoff = Math.min(backoff * 2, 5000);
  };
  ws.onmessage = (e) => onMessage(JSON.parse(e.data));
}
function send(msg) {
  if (S.ws && S.ws.readyState === 1) { S.ws.send(JSON.stringify(msg)); return true; }
  toast("Not connected to the local server");
  return false;
}

function onMessage(m) {
  switch (m.type) {
    case "config":
      $("#engine-label").textContent = m.engine || BOOT.engine;
      return;
    case "sessions":
      S.sessions = m.sessions || [];
      renderSessions();
      return;
    case "session":
      showSession(m);
      return;
    case "render": {
      const w = S.renderWait.get(m.req);
      if (w) { S.renderWait.delete(m.req); w(m); }
      return;
    }
  }
  // engine events
  const sid = m.session_id;
  if (sid && S.adopting && !S.current) { S.current = sid; S.adopting = false; }
  if (m.type === "user" && sid) S.running.add(sid);
  if (m.type === "done" && sid) S.running.delete(sid);
  if (sid && sid !== S.current) return;
  if (!sid && m.type === "error") { toast(m.message); return; }
  handleEvent(m, true);
  if (m.type === "done") setBusy(false);
}

/* ---------------- sessions ---------------- */
function renderSessions() {
  const list = $("#session-list");
  list.innerHTML = "";
  for (const s of S.sessions) {
    const b = el("button", "session" + (s.id === S.current ? " active" : ""));
    b.textContent = s.title || "Untitled";
    b.title = s.title || "";
    b.onclick = () => { if (s.id !== S.current) send({ op: "load_session", id: s.id }); };
    list.appendChild(b);
  }
  const cur = S.sessions.find((s) => s.id === S.current);
  $("#chat-title").textContent = cur ? cur.title : "New chat";
}

function clearChat() {
  const msgs = $("#messages");
  msgs.innerHTML = "";
  msgs.appendChild(emptyState());
  S.turn = null;
  S.structures = [];
  S.spectra = [];
  renderSpectraTab();
  renderStructuresTab();
}
let EMPTY_HTML = null;
function emptyState() {
  const d = el("div", "empty", EMPTY_HTML);
  d.id = "empty";
  return d;
}

function newChat() {
  S.current = null;
  S.adopting = false;
  clearChat();
  setBusy(false);
  renderSessions();
  $("#input").focus();
}

function showSession(m) {
  S.current = m.id;
  S.adopting = false;
  clearChat();
  for (const ev of m.history || []) handleEvent(ev, false);
  if (S.turn && !m.running) S.turn.finish();
  setBusy(!!m.running);
  if (m.running) S.running.add(m.id);
  renderSessions();
  scrollToBottom(true);
}

/* ---------------- event rendering ---------------- */
function handleEvent(ev, live) {
  if (ev.type === "user") {
    S.turn && S.turn.finish();
    addUserMessage(ev.text, ev.attachments || []);
    S.turn = new Turn(live);
    return;
  }
  if (!S.turn) S.turn = new Turn(live);
  S.turn.handle(ev);
  if (live) scrollToBottom();
}

function addUserMessage(text, attachments) {
  const empty = $("#empty");
  if (empty) empty.remove();
  const row = el("div", "msg user");
  const bubble = el("div", "user-bubble");
  if (attachments.length) {
    const chips = el("div", "chips");
    for (const a of attachments) chips.appendChild(chip(a, false));
    bubble.appendChild(chips);
  }
  const t = el("div");
  t.textContent = text;
  bubble.appendChild(t);
  row.appendChild(bubble);
  $("#messages").appendChild(row);
}

class Turn {
  constructor(live) {
    const empty = $("#empty");
    if (empty) empty.remove();
    this.live = live;
    this.root = el("div", "msg assistant");
    $("#messages").appendChild(this.root);
    this.cur = null;      // {kind, el, text}
    this.tools = new Map();
    this.pendingRender = false;
    this.done = false;
  }
  block(kind) {
    if (this.cur && this.cur.kind === kind) return this.cur;
    this.closeThinking();
    let b;
    if (kind === "text") {
      const e = el("div", "block text prose");
      b = { kind, el: e, text: "" };
    } else if (kind === "thinking") {
      const e = el("div", "block fold thinking open" + (this.live ? " live" : ""));
      const head = el("button", "fold-head", `${ICON.think}<span class="label">Thinking…</span>${ICON.chev}`);
      const body = el("div", "fold-body");
      head.onclick = () => e.classList.toggle("open");
      e.append(head, body);
      b = { kind, el: e, body, text: "" };
    }
    this.root.appendChild(b.el);
    this.cur = b;
    return b;
  }
  closeThinking() {
    if (this.cur && this.cur.kind === "thinking") {
      const e = this.cur.el;
      e.classList.remove("live", "open");
      $(".label", e).textContent = "Thought process";
    }
  }
  renderText(b) {
    if (!this.live) { b.el.innerHTML = md(b.text); return; }
    if (this.pendingRender) return;
    this.pendingRender = true;
    requestAnimationFrame(() => {
      this.pendingRender = false;
      b.el.innerHTML = md(b.text);
      if (!this.done) b.el.classList.add("cursor-host");
      this.cursor();
      scrollToBottom();
    });
  }
  cursor() {
    $$(".cursor", this.root).forEach((c) => c.classList.remove("cursor"));
    if (this.done || !this.live) return;
    const b = this.cur;
    if (b && b.kind === "text") {
      const last = b.el.lastElementChild || b.el;
      last.classList.add("cursor");
    }
  }
  handle(ev) {
    switch (ev.type) {
      case "thinking_delta": {
        const b = this.block("thinking");
        b.text += ev.text;
        b.body.textContent = b.text;
        break;
      }
      case "text_delta": {
        const b = this.block("text");
        b.text += ev.text;
        this.renderText(b);
        break;
      }
      case "tool_use": {
        this.closeThinking();
        this.cur = null;
        const card = toolCard(ev, this.live);
        this.tools.set(ev.id, card);
        this.root.appendChild(card.el);
        break;
      }
      case "tool_result": {
        const card = this.tools.get(ev.id);
        if (card) card.result(ev);
        break;
      }
      case "structure": {
        this.closeThinking();
        this.cur = null;
        const wrap = el("div", "block");
        wrap.appendChild(structureCard(ev));
        this.root.appendChild(wrap);
        S.structures.push(ev);
        renderStructuresTab();
        break;
      }
      case "spectrum": {
        this.closeThinking();
        this.cur = null;
        const wrap = el("div", "block");
        wrap.appendChild(spectrumCard(ev));
        this.root.appendChild(wrap);
        S.spectra.push(ev);
        renderSpectraTab();
        break;
      }
      case "usage": {
        this.usage = ev;
        break;
      }
      case "error": {
        this.closeThinking();
        this.cur = null;
        const e = el("div", "block err-card");
        e.textContent = ev.message || "error";
        this.root.appendChild(e);
        break;
      }
      case "done":
        this.finish(ev);
        break;
    }
  }
  finish(ev) {
    if (this.done) return;
    this.done = true;
    this.closeThinking();
    // flush pending markdown
    for (const t of $$(".block.text", this.root)) t.classList.remove("cursor-host");
    if (this.cur && this.cur.kind === "text") this.cur.el.innerHTML = md(this.cur.text);
    $$(".cursor", this.root).forEach((c) => c.classList.remove("cursor"));
    for (const c of this.tools.values()) c.settle();
    const bits = [];
    if (this.usage) bits.push(`${fmtTok(this.usage.input_tokens)} in · ${fmtTok(this.usage.output_tokens)} out`);
    if (ev && ev.stop_reason && ev.stop_reason !== "end_turn") bits.push(`stopped: ${ev.stop_reason}`);
    if (bits.length) this.root.appendChild(el("div", "usage", esc(bits.join("  ·  "))));
  }
}
const fmtTok = (n) => (n >= 1000 ? (n / 1000).toFixed(1) + "k" : String(n ?? 0));

function prettyTool(name) {
  const m = /^mcp__([^_]+(?:_[^_]+)*)__(.+)$/.exec(name || "");
  return m ? m[2] : name || "tool";
}
function argSummary(input) {
  if (!input || typeof input !== "object") return "";
  for (const k of ["smiles", "query", "name", "description", "prompt", "pattern"]) {
    if (typeof input[k] === "string") return input[k];
  }
  const v = Object.values(input).find((x) => typeof x === "string");
  return v || "";
}

function toolCard(ev, live) {
  const e = el("div", "block fold tool");
  const summary = argSummary(ev.input);
  const head = el("button", "fold-head",
    `${ICON.tool}<span class="label"><b>${esc(prettyTool(ev.name))}</b>${summary ? `<span class="arg">${esc(summary.length > 70 ? summary.slice(0, 70) + "…" : summary)}</span>` : ""}</span>` +
    `<span class="status">${live ? '<span class="spin"></span>' : ""}</span>${ICON.chev}`);
  const body = el("div", "fold-body");
  const io = el("div", "io");
  io.innerHTML = `<div class="io-label">Input</div><pre>${esc(JSON.stringify(ev.input ?? {}, null, 2))}</pre>`;
  body.appendChild(io);
  head.onclick = () => e.classList.toggle("open");
  e.append(head, body);
  let settled = false;
  return {
    el: e,
    result(r) {
      settled = true;
      const st = $(".status", head);
      st.className = "status " + (r.is_error ? "err" : "ok");
      st.innerHTML = r.is_error ? ICON.err : ICON.ok;
      if (r.is_error) e.classList.add("error");
      const out = el("div", "io");
      out.innerHTML = `<div class="io-label">${r.is_error ? "Error" : "Result"}</div><pre class="result">${esc(r.text ?? "")}</pre>`;
      body.appendChild(out);
    },
    settle() { if (!settled) $(".status", head).innerHTML = ""; },
  };
}

function structureCard(s) {
  const card = el("div", "structure-card");
  const svg = el("div", "svg-wrap", s.svg || "");
  const meta = el("div", "meta");
  if (s.caption) meta.appendChild(el("div", "caption", esc(s.caption)));
  meta.appendChild(el("div", "smiles", esc(s.smiles || "")));
  const actions = el("div", "actions");
  const open = el("button", "btn primary", `${ICON.open}Open in sketcher`);
  open.onclick = () => openInSketcher(s.molfile || s.smiles, s.highlight_atoms || []);
  const copy = el("button", "btn", `${ICON.copy}Copy SMILES`);
  copy.onclick = async () => {
    try { await navigator.clipboard.writeText(s.smiles || ""); toast("SMILES copied"); }
    catch { toast("Clipboard not available"); }
  };
  actions.append(open, copy);
  meta.appendChild(actions);
  card.append(svg, meta);
  return card;
}

function spectrumCard(s) {
  const card = el("div", "structure-card spectrum-card");
  const img = document.createElement("img");
  img.src = `data:image/png;base64,${s.png}`;
  img.alt = s.caption || "spectrum";
  img.style.width = "100%";
  const meta = el("div", "meta");
  if (s.caption) meta.appendChild(el("div", "caption", esc(s.caption)));
  card.append(img, meta);
  return card;
}

function renderSpectraTab() {
  const box = $("#spectra");
  if (!box) return;
  box.innerHTML = "";
  if (!S.spectra.length) {
    box.appendChild(el("div", "panel-empty", "Spectra Claude processes in this chat collect here."));
    return;
  }
  for (const s of S.spectra.slice().reverse()) box.appendChild(spectrumCard(s));
}

function renderStructuresTab() {
  const box = $("#structures");
  box.innerHTML = "";
  $("#struct-count").textContent = S.structures.length ? String(S.structures.length) : "";
  if (!S.structures.length) {
    box.appendChild(el("div", "panel-empty", "Structures Claude draws in this chat collect here."));
    return;
  }
  for (const s of S.structures.slice().reverse()) box.appendChild(structureCard(s));
}

/* ---------------- Ketcher ---------------- */
function ketcherNow() {
  try { return $("#ketcher").contentWindow.ketcher || null; } catch { return null; }
}
async function ketcher(timeoutMs = 20000) {
  const t0 = Date.now();
  for (;;) {
    const k = ketcherNow();
    if (k && k.editor) return k;
    if (Date.now() - t0 > timeoutMs) throw new Error("Sketcher is still loading");
    await new Promise((r) => setTimeout(r, 120));
  }
}
/* Atom ids in Ketcher's struct are pool keys; their iteration order is molfile atom order. */
function atomIds(k) { return Array.from(k.editor.struct().atoms.keys()); }

async function readSketch() {
  const k = await ketcher();
  const ids = atomIds(k);
  if (!ids.length) throw new Error("The sketcher is empty");
  const molfile = await k.getMolfile("v2000");
  let smiles = "";
  try { smiles = await k.getSmiles(); } catch { /* reactions etc. */ }
  const sel = k.editor.selection() || {};
  const selected = (sel.atoms || []).map((id) => ids.indexOf(id)).filter((i) => i >= 0).sort((a, b) => a - b);
  return { kind: "structure", molfile, smiles, selected_atoms: selected };
}

async function openInSketcher(structure, highlight) {
  setRightOpen(true);
  selectTab("sketcher");
  try {
    const k = await ketcher();
    await k.setMolecule(structure);
    highlightAtoms(k, highlight || []);
  } catch (e) {
    toast("Could not load into sketcher: " + (e.message || e));
  }
}
function highlightAtoms(k, idx) {
  try {
    const hl = k.editor.highlights;
    hl.clear();
    if (!idx.length) return;
    const ids = atomIds(k);
    const atoms = idx.map((i) => ids[i]).filter((x) => x !== undefined);
    const set = new Set(atoms);
    const bonds = [];
    for (const [bid, b] of k.editor.struct().bonds) if (set.has(b.begin) && set.has(b.end)) bonds.push(bid);
    hl.create({ atoms, bonds, rgroupAttachmentPoints: [], color: "#F2B8A0" });
  } catch (e) {
    console.warn("highlight failed", e);
  }
}

/* ---------------- composer ---------------- */
function render(payload) {
  const req = ++S.renderReq;
  return new Promise((resolve) => {
    S.renderWait.set(req, resolve);
    send({ op: "render", req, ...payload });
    setTimeout(() => { if (S.renderWait.delete(req)) resolve({ error: "timeout" }); }, 10000);
  });
}

async function attachFromSketcher() {
  let a;
  try { a = await readSketch(); } catch (e) { toast(e.message || String(e)); return; }
  const r = await render({ molfile: a.molfile, highlight_atoms: a.selected_atoms });
  if (r.error) { toast("RDKit could not read the sketch: " + r.error); return; }
  a.svg = r.svg;
  if (!a.smiles) a.smiles = r.smiles;
  S.pending.push(a);
  renderPending();
  updateSend();
  $("#input").focus();
}

function chip(a, removable, onRemove) {
  const c = el("div", "chip");
  const thumb = el("div", "thumb", a.svg || "");
  const n = (a.selected_atoms || []).length;
  const txt = el("div", "chip-text",
    `<div class="chip-title">Structure${n ? ` · ${n} atom${n > 1 ? "s" : ""} selected` : ""}</div><div class="chip-sub">${esc(a.smiles || "")}</div>`);
  c.append(thumb, txt);
  c.title = "Open in sketcher";
  const open = () => openInSketcher(a.molfile || a.smiles, a.selected_atoms || []);
  if (removable) {
    thumb.onclick = open;
    const x = el("button", "x", "×");
    x.title = "Remove";
    x.onclick = onRemove;
    c.appendChild(x);
  } else {
    c.onclick = open;
  }
  return c;
}
function renderPending() {
  const box = $("#chips");
  box.innerHTML = "";
  S.pending.forEach((a, i) => box.appendChild(chip(a, true, () => { S.pending.splice(i, 1); renderPending(); updateSend(); })));
}

function busy() { return S.current ? S.running.has(S.current) : S.adopting; }
function setBusy(b) {
  const btn = $("#send");
  btn.classList.toggle("stop", b);
  btn.title = b ? "Stop" : "Send (Enter)";
  updateSend();
}
function updateSend() {
  const btn = $("#send");
  if (btn.classList.contains("stop")) { btn.disabled = false; return; }
  btn.disabled = !($("#input").value.trim() || S.pending.length);
}

function submit() {
  if ($("#send").classList.contains("stop")) {
    if (S.current) send({ op: "cancel", session_id: S.current });
    return;
  }
  const text = $("#input").value.trim();
  if (!text && !S.pending.length) return;
  const attachments = S.pending.slice();
  if (!S.current) S.adopting = true;
  if (!send({ op: "send", session_id: S.current, text, attachments })) { S.adopting = false; return; }
  $("#input").value = "";
  autosize();
  S.pending = [];
  renderPending();
  setBusy(true);
}

function autosize() {
  const t = $("#input");
  t.style.height = "auto";
  t.style.height = Math.min(t.scrollHeight, 240) + "px";
}

/* ---------------- right pane ---------------- */
function setRightOpen(open) { $("#app").classList.toggle("right-open", open); }
function selectTab(name) {
  $$(".tab").forEach((t) => t.classList.toggle("active", t.dataset.tab === name));
  $$(".panel").forEach((p) => p.classList.toggle("active", p.dataset.panel === name));
}
function initResizer() {
  const r = $("#resizer");
  r.addEventListener("mousedown", (e) => {
    e.preventDefault();
    r.classList.add("drag");
    document.body.classList.add("dragging");
    const move = (ev) => {
      const w = Math.max(380, Math.min(window.innerWidth - 264 - 420, window.innerWidth - ev.clientX));
      document.documentElement.style.setProperty("--right-w", w + "px");
    };
    const up = () => {
      r.classList.remove("drag");
      document.body.classList.remove("dragging");
      window.removeEventListener("mousemove", move);
      window.removeEventListener("mouseup", up);
    };
    window.addEventListener("mousemove", move);
    window.addEventListener("mouseup", up);
  });
}

/* ---------------- misc ---------------- */
function nearBottom() { const s = $("#scroller"); return s.scrollHeight - s.scrollTop - s.clientHeight < 140; }
let stick = true;
function scrollToBottom(force) {
  const s = $("#scroller");
  if (force || stick) s.scrollTop = s.scrollHeight;
}
let toastTimer;
function toast(msg) {
  const t = $("#toast");
  t.textContent = msg;
  t.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => t.classList.remove("show"), 2600);
}

/* ---------------- boot ---------------- */
window.addEventListener("DOMContentLoaded", () => {
  EMPTY_HTML = $("#empty").innerHTML;
  $("#engine-label").textContent = BOOT.engine || "connecting…";
  $("#new-chat").onclick = newChat;
  $("#send").onclick = submit;
  $("#attach").onclick = attachFromSketcher;
  $("#toggle-right").onclick = () => setRightOpen(!$("#app").classList.contains("right-open"));
  $("#close-right").onclick = () => setRightOpen(false);
  $$(".tab").forEach((t) => (t.onclick = () => selectTab(t.dataset.tab)));
  const input = $("#input");
  input.addEventListener("input", () => { autosize(); updateSend(); });
  input.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); submit(); }
  });
  $("#scroller").addEventListener("scroll", () => { stick = nearBottom(); });
  initResizer();
  connect();
  input.focus();
});

/* exposed for tests / devtools */
window.CC = { S, readSketch, openInSketcher, ketcher, atomIds };
