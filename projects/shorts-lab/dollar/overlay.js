// Captions, the running total and the two labels for "one dollar a day" (drawn over the 3D frames). TRACK comes from dollar/track.js.
window["dollar1-q"] = function (tm, bg) {
  const C = tm.cues, L = tm.lines, K = window.TRACK; BOIL = 0; g.filter = "saturate(1.22) contrast(1.04)"; g.drawImage(bg, 0, 0, 1080, 1920); g.filter = "none";
  const st = L.map(l => l.start - .1), n = v => Math.round(v).toLocaleString("en-GB"), f = Math.min(K.money.length - 1, Math.round(T * 24)), p = t0 => pop((T - t0) / .22);
  const big = (s, y, size, k = 1, col = "#fff", x = 540) => { if (k <= 0) return; g.save(); g.translate(x, y); g.scale(k, k); g.font = `900 ${size}px "Inter Display", Inter`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; g.lineWidth = size * .2; g.strokeStyle = "rgba(12,12,16,.95)"; g.strokeText(s, 0, 0); g.fillStyle = col; g.fillText(s, 0, 0); g.restore(); };
  if (T < st[1]) { big("$1 a day", 235, 150, 1, GOLD); big("for 50 years = ?", 375, 88, 1); }
  else if (T < st[2]) { const v = 18262 * Math.min(1, (T - st[1]) / (C.d_in + .35 - st[1])); big("saved", 215, 74, 1); big("$" + n(v), 335, 150, 1, GOLD); }
  else if (T < st[8]) {
    const y = Math.floor(K.year[f]), fall = T > C.d_half - .5 && T < C.d_keep + .1; if (T < st[7]) { big(fall ? "2008 to 2009" : String(T > C.d_keep ? Math.max(2009, y) : Math.min(2007, y)), 215, 80, 1); big("$" + n(K.money[f]), 335, 150, 1, fall ? "#ff5a47" : GOLD); }
    else if (T > st[7] + 1.0) { big("first 44 years", 1000, 58, p(st[7] + 1.1), GOLD, 380); big("$380,000", 1080, 70, p(st[7] + 1.1), GOLD, 380); if (T > C.d_more - .1) { big("last 6 years", 500, 58, p(C.d_more - .1), "#ff5a47", 560); big("$435,000", 580, 70, p(C.d_more - .1), "#ff5a47", 560); } }
  }
  if (T > C.d_keep && T < st[6]) { const k = pop((T - C.d_keep) / .3) * (1 - ease((T - st[6] + .2) / .2)); g.save(); g.translate(540, 1650); g.scale(k, k); g.fillStyle = "#e62117"; g.beginPath(); g.roundRect(-190, -42, 380, 84, 42); g.fill(); g.fillStyle = "#fff"; g.font = "800 42px Inter"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("Subscribe", 0, 2); g.restore(); }
  if (T > st[6] && T < st[8]) { g.save(); g.font = "600 30px Inter"; g.textAlign = "center"; g.fillStyle = "rgba(255,255,255,.95)"; g.strokeStyle = "rgba(12,12,16,.8)"; g.lineWidth = 7; g.lineJoin = "round"; for (const [s, y] of [["Jan 1977 to Dec 2026, dividends reinvested, before fees and tax.", 1640], ["Past growth doesn't promise future growth.", 1680]]) { g.strokeText(s, 540, y); g.fillText(s, 540, y); } g.restore(); }
  L[0].chunks[0].start = Math.min(L[0].chunks[0].start, -.3); caption(L, { font: "900 72px Inter", y: 1440 });
};
