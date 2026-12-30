// Captions, counters and labels over the 3D frames.
window.penny = function (tm, bg) {
  const C = tm.cues, L = tm.lines; BOIL = 0; g.drawImage(bg, 0, 0, 1080, 1920);
  const st = L.map(l => l.start - .1), big = (s, y, size, k = 1, col = "#fff") => { if (k <= 0) return; g.save(); g.translate(540, y); g.scale(k, k); g.font = `900 ${size}px "Inter Display", Inter`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; g.lineWidth = size * .2; g.strokeStyle = "rgba(12,12,16,.92)"; g.strokeText(s, 0, 0); g.fillStyle = col; g.fillText(s, 0, 0); g.restore(); };
  const n = (v) => Math.round(v).toLocaleString("en-GB");
  if (T >= st[1] && T < st[2]) { const v = 83e6 * ease((T - st[1]) / (C.p_rich - st[1] + 1.1)); big("$" + n(v), 250, 138, 1, GOLD); }
  if (T >= st[2] && T < st[3]) { const v = 8.3e9 * ease((T - st[2]) / (C.p_billion - st[2] + .3)); big(n(v), 230, 128, 1, GOLD); if (T > C.p_billion) big("coins", 345, 84, pop((T - C.p_billion) / .2)); }
  if (T >= C.p_heap + .5 && T < st[4]) { big("12 metres", 300, 118, pop((T - C.p_heap - .5) / .25), GOLD); big("4 storeys", 415, 84, pop((T - C.p_heap - .9) / .25)); }
  if (T >= C.p_eiffel && T < st[5]) big("20,000 tonnes", 240, 122, pop((T - C.p_eiffel) / .25), GOLD);
  if (T >= st[6] + .2 && T < st[7]) { const y = 263 * clamp((T - st[6] - .2) / (C.p_years - st[6] - .1)); big("Year " + n(Math.max(1, y)), 240, 150, 1, GOLD); }
  if (T >= st[5] + .1 && T < st[6] + 1.6) { const k = pop((T - st[5] - .1) / .3) * (1 - ease((T - st[6] - 1.35) / .25)); if (k > 0) { g.save(); g.translate(540, 1490); g.scale(k, k); g.fillStyle = "#e62117"; g.beginPath(); g.roundRect(-330, -52, 660, 104, 52); g.fill(); g.fillStyle = "#fff"; g.font = "800 44px Inter"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("Subscribe for more like this", 0, 2); g.restore(); } }
  caption(L, { font: "900 66px Inter" });
};
