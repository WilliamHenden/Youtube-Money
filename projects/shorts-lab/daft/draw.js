// Wobbly stickman drawing kit: thick shaky lines, big heads, tiny bodies. Everything is drawn from the time, so any frame can be redrawn.
const cv = document.getElementById("c"), g = cv.getContext("2d");
const INK = "#191919", PAPER = "#fbf3df", RED = "#e0402c", PURPLE = "#8a45c4", GOLD = "#f7c52b", GREEN = "#69ad4c", BLUE = "#4b95dd", SKIN = "#fff8ea";
let T = 0, BOIL = 0;
const hash = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
let SEED = 0; const jit = a => (hash(++SEED + BOIL * 977) - .5) * 2 * a;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t;
const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const pop = x => { x = clamp(x); return x === 0 ? 0 : 1 + 2.2 * Math.pow(x - 1, 3) + 1.2 * Math.pow(x - 1, 2); };   // overshoots, then settles
const since = (t0, d = .35) => clamp((T - t0) / d);
function line(pts, { w = 9, col = INK, fill = null, close = false, j = 2.6, off = 7 } = {}) {
  const p = pts.map(([x, y]) => [x + jit(j), y + jit(j)]), n = p.length;
  const trace = (dx, dy) => { g.beginPath();
    if (n < 3 && !close) { g.moveTo(p[0][0] + dx, p[0][1] + dy); g.lineTo(p[n - 1][0] + dx, p[n - 1][1] + dy); return; }
    const m = (a, b) => [(a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy];
    if (close) { g.moveTo(...m(p[n - 1], p[0])); for (let i = 0; i < n; i++) g.quadraticCurveTo(p[i][0] + dx, p[i][1] + dy, ...m(p[i], p[(i + 1) % n])); g.closePath(); }
    else { g.moveTo(p[0][0] + dx, p[0][1] + dy); for (let i = 1; i < n - 1; i++) g.quadraticCurveTo(p[i][0] + dx, p[i][1] + dy, ...m(p[i], p[i + 1])); g.lineTo(p[n - 1][0] + dx, p[n - 1][1] + dy); } };
  if (fill) { trace(off, off * .6); g.fillStyle = fill; g.fill(); }        // colour slips off the lines, like a bad print
  if (w) { trace(0, 0); g.strokeStyle = col; g.lineWidth = w; g.lineCap = g.lineJoin = "round"; g.stroke(); }
}
function poly(pts, o = {}) { const p = pts.map(([x, y]) => [x + jit(o.j ?? 3), y + jit(o.j ?? 3)]); const tr = (d) => { g.beginPath(); p.forEach((q, i) => g[i ? "lineTo" : "moveTo"](q[0] + d, q[1] + d * .6)); g.closePath(); };
  if (o.fill) { tr(o.off ?? 7); g.fillStyle = o.fill; g.fill(); } if (o.w !== 0) { tr(0); g.strokeStyle = o.col || INK; g.lineWidth = o.w ?? 9; g.lineJoin = "round"; g.stroke(); } }
const box = (x, y, w, h, o) => poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], o);
function blob(x, y, rx, ry, o = {}, lumps = 0, seed = 1, n = 12) { const p = []; for (let i = 0; i < n; i++) { const a = i / n * 6.283, k = 1 + lumps * (hash(seed * 31 + i) - .5); p.push([x + Math.cos(a) * rx * k * 1.04, y + Math.sin(a) * ry * k * 1.04]); } line(p, { ...o, close: true }); }
function text(s, x, y, size, { col = INK, font = "Marker", rot = 0, out = 0, outCol = "#fff", align = "center" } = {}) {
  g.save(); g.translate(x, y); g.rotate(rot + jit(.006)); g.font = `${size}px ${font}`; g.textAlign = align; g.textBaseline = "middle"; g.lineJoin = "round";
  if (out) { g.strokeStyle = outCol; g.lineWidth = out; g.strokeText(s, 0, 0); } g.fillStyle = col; g.fillText(s, 0, 0); g.restore(); }
function at(x, y, s, r, fn) { g.save(); g.translate(x, y); g.rotate(r); g.scale(s, s); fn(); g.restore(); }
function coin(x, y, r) { blob(x, y, r, r, { fill: GOLD, w: Math.max(4, r * .16), off: 3 }); line([[x, y - r * .4], [x, y + r * .4]], { w: Math.max(3, r * .16), j: 1 }); }

// The little big-headed man. (x, y) is where his feet are. mood: 0 calm, 1 shouting, 2 worried, 3 smug, 4 dead
function guy(o) {
  const { x, y, s = 1, flip = 1, seed = 1, hw = 118, hh = 128, robe = null, helmet = false, laurel = false, beard = null, hair = null, mood = 0, arms = [.5, .5], walk = null, rot = 0, look = [0, 0], talk = 0, eyes = null, belly = 0, sword = false, name = null, squash = 1 } = o;
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(s * flip, s * squash);
  const bob = walk == null ? 0 : Math.abs(Math.sin(walk)) * -12, hip = -92 + bob, neck = -205 + bob;
  for (const k of [-1, 1]) { const a = walk == null ? k * .22 : Math.sin(walk + (k > 0 ? 3.14 : 0)) * .62; const fx = Math.sin(a) * 92, fy = -4 + (walk == null ? 0 : Math.max(0, Math.cos(walk + (k > 0 ? 3.14 : 0))) * -14); line([[0, hip], [fx * .5, (hip + fy) / 2], [fx, fy]]); line([[fx - 4, fy], [fx + 26, fy + 2]], { w: 11 }); }
  if (robe) line([[-34 - belly * .6, neck + 18], [30 + belly, neck + 22], [58 + belly, hip + 34], [50, hip + 58], [-56, hip + 58], [-54, hip + 20]], { fill: robe, close: true });
  else line([[0, neck], [3, hip]], {});
  const arm = (k, a, L = 100) => { const ax = k * 24, ay = neck + 42, ex = ax + k * Math.cos(a - 1.57) * L * .55, ey = ay - Math.sin(a - 1.57) * L * .55, hx = ax + k * Math.cos(a - 1.4) * L, hy = ay - Math.sin(a - 1.4) * L; line([[ax, ay], [ex, ey + 6], [hx, hy]], { w: 9 }); blob(hx, hy, 13, 13, { fill: SKIN, w: 7, off: 2 }, 0, 1, 7); return [hx, hy]; };
  arm(-1, arms[0]); const H = arm(1, arms[1]);
  if (sword) { g.save(); g.translate(...H); g.rotate((o.swordRot ?? -.3)); poly([[-9, 0], [9, 0], [7, -120], [0, -142], [-7, -120]], { fill: "#dfe6ec", w: 6, off: 3 }); line([[-26, 0], [26, 0]], { w: 10 }); g.restore(); }
  // head: a wonky potato
  const cy = neck - hh * .82, tilt = o.tilt || 0; g.save(); g.translate(0, neck); g.rotate(tilt); g.translate(0, -neck);
  if (helmet) { line([[-hw * .2, cy - hh * 1.02], [-hw * .9, cy - hh * 1.62], [hw * .1, cy - hh * 1.78], [hw * .95, cy - hh * 1.42], [hw * .35, cy - hh * 1.0]], { fill: RED, close: true }); }
  blob(0, cy, hw, hh, { fill: SKIN, w: 10 }, .16, seed, 11);
  if (helmet) line([[-hw * 1.03, cy + hh * .1], [-hw * 1.06, cy - hh * .5], [-hw * .5, cy - hh * 1.12], [hw * .5, cy - hh * 1.12], [hw * 1.06, cy - hh * .5], [hw * 1.03, cy + hh * .1], [hw * .82, cy - hh * .32], [0, cy - hh * .42], [-hw * .82, cy - hh * .32]], { fill: "#c9a24a", close: true });
  if (hair) for (const k of [-1, 1]) for (let i = 0; i < 4; i++) line([[k * hw * .92, cy - 10 - i * 15], [k * (hw * 1.18 + i * 3), cy - 22 - i * 22]], { w: 8, col: hair });
  if (laurel) for (const k of [-1, 1]) for (let i = 0; i < 5; i++) { const a = 1.57 + k * (.25 + i * .27), lx = Math.cos(a) * hw * 1.02, ly = cy - Math.sin(a) * hh * 1.05; g.save(); g.translate(lx, ly); g.rotate(-a + k * .9); blob(0, 0, 24, 11, { fill: GREEN, w: 6, off: 3 }, 0, 1, 7); g.restore(); }
  if (beard) line([[-hw * .8, cy + hh * .3], [-hw * .55, cy + hh * 1.12], [0, cy + hh * 1.42], [hw * .55, cy + hh * 1.12], [hw * .8, cy + hh * .3], [0, cy + hh * .52]], { fill: beard, close: true, w: 8 });
  const ey = cy - hh * .04 + (helmet ? 14 : 0), E = [[-hw * .38, 34, 38], [hw * .36, 26, 29]];             // one eye bigger than the other, always
  E.forEach(([ex, rx, ry], i) => {
    if (mood === 4) { line([[ex - 20, ey - 20], [ex + 20, ey + 20]], { w: 10 }); line([[ex + 20, ey - 20], [ex - 20, ey + 20]], { w: 10 }); return; }
    if (eyes === "coins") { coin(ex, ey, 34 + 4 * Math.sin(T * 14 + i)); return; }
    blob(ex, ey, rx, ry, { fill: "#fff", w: 7, off: 0 }, 0, 1, 9); const drift = i ? Math.sin(T * 1.7 + seed) * 5 : 0; g.fillStyle = INK; g.beginPath(); g.arc(ex + look[0] * rx * .5 + drift, ey + look[1] * ry * .5, mood === 2 ? 7 : 10, 0, 7); g.fill();
    if (mood === 3) line([[ex - rx - 2, ey - 8], [ex + rx + 2, ey - 14]], { w: 9 });
    if (mood === 1) line([[ex - rx, ey - ry - (i ? 4 : 22)], [ex + rx, ey - ry - (i ? 22 : 4)]], { w: 10 });
    if (mood === 2) line([[ex - rx, ey - ry - (i ? 20 : 2)], [ex + rx, ey - ry - (i ? 2 : 20)]], { w: 8 }); });
  const my = cy + hh * .52, m = talk ? .35 + .65 * Math.abs(Math.sin(T * 17 + seed)) : 0;
  if (mood === 1 || talk) { blob(0, my, 30 + 16 * m, 8 + 40 * m, { fill: "#7d1f1f", w: 8, off: 0 }, 0, 1, 9); if (m > .3) line([[-16, my - 30 * m], [16, my - 30 * m]], { w: 11, col: "#fff" }); }
  else if (mood === 2) line([[-34, my + 6], [-14, my - 6], [6, my + 7], [30, my - 5]], { w: 8 }); else if (mood === 3) line([[-34, my - 4], [0, my + 14], [44, my - 16]], { w: 9 }); else if (mood === 4) line([[-26, my + 6], [26, my + 6]], { w: 8 }); else line([[-24, my], [26, my + 3]], { w: 8 });
  if (mood === 4) blob(24, my + 24, 13, 20, { fill: "#f08a96", w: 6, off: 0 }, 0, 1, 7);
  line([[4, ey + 18], [22, ey + 44], [2, ey + 48]], { w: 7 });
  if (mood === 2) for (let i = 0; i < 3; i++) { const k = (T * 1.6 + i / 3) % 1; blob(hw * 1.1 + i * 16, cy - hh * .5 + k * 80, 7, 11, { fill: "#8fd0f5", w: 4, off: 0 }, 0, 1, 6); }
  g.restore(); g.restore();
  if (name) { }
}
function bubble(x, y, w, h, tx, ty, s, size, k = 1) { if (k <= 0) return; at(x, y, k, 0, () => { blob(0, 0, w, h, { fill: "#fff", w: 9, off: 5 }, .06, 5, 14); line([[tx * .45 - 22, h * .82], [tx, ty], [tx * .45 + 26, h * .78]], { fill: "#fff", w: 9, off: 0 }); g.fillStyle = "#fff"; g.beginPath(); g.ellipse(tx * .45, h * .7, 34, 24, 0, 0, 7); g.fill(); s.split("\n").forEach((l, i, a) => text(l, 0, (i - (a.length - 1) / 2) * size * 1.05, size)); }); }
function paper(col = PAPER) { g.fillStyle = col; g.fillRect(-60, -160, 1200, 2200); g.globalAlpha = .06; g.strokeStyle = "#3a6ea5"; g.lineWidth = 3; for (let y = 90; y < 1920; y += 78) { g.beginPath(); g.moveTo(0, y); g.lineTo(1080, y); g.stroke(); } g.globalAlpha = 1; }
function ground(y = 1120, col = "#ecd9a4") { g.fillStyle = col; g.fillRect(-60, y + 4, 1200, 1000); line([[-40, y], [260, y + 5], [560, y - 4], [830, y + 6], [1130, y]], { w: 10 }); for (let i = 0; i < 9; i++) { const x = 60 + i * 122; line([[x, y + 26 + 20 * hash(i)], [x + 34, y + 24 + 20 * hash(i)]], { w: 6, col: "#b9a87c" }); } }
// Captions: *highlighted* words, wrapped to at most two lines, clear of the Shorts buttons
function caption(lines, { font = "900 66px Inter", up = false, hi = GOLD, y = 1300 } = {}) {
  let c = null; for (const l of lines) for (const k of l.chunks) if (T >= k.start - .06 && T < k.end + .12) c = k; if (!c) return;
  const words = []; let on = false; for (const w of c.show.split(/\s+/)) { const st = w.startsWith("*"); if (st) on = true; const en = /\*[.,!?]*$/.test(w) && (w.length > 1); words.push([up ? w.replace(/\*/g, "").toUpperCase() : w.replace(/\*/g, ""), on]); if (en) on = false; }
  g.save(); g.font = font; g.textBaseline = "middle"; g.textAlign = "left"; g.lineJoin = "round"; const sp = g.measureText(" ").width, W = words.map(w => g.measureText(w[0]).width), tot = W.reduce((a, b) => a + b + sp, -sp);
  const nl = Math.ceil(tot / 860), rows = [[]]; let acc = 0; words.forEach((w, i) => { if (rows.length < nl && acc + W[i] * .5 > tot / nl * rows.length) rows.push([]); rows[rows.length - 1].push(i); acc += W[i] + sp; });
  const lh = parseInt(font.match(/(\d+)px/)[1]) * 1.18, k = .92 + .08 * pop((T - c.start + .06) / .16); g.translate(540, y); g.scale(k, k);
  rows.forEach((r, ri) => { let x = -r.reduce((a, i) => a + W[i] + sp, -sp) / 2; const yy = (ri - (rows.length - 1) / 2) * lh; for (const i of r) { g.lineWidth = 17; g.strokeStyle = "#101010"; g.strokeText(words[i][0], x, yy); g.fillStyle = words[i][1] ? hi : "#fff"; g.fillText(words[i][0], x, yy); x += W[i] + sp; } }); g.restore();
}
