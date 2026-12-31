// Captions, counters and the small subscribe sign for the Cash Machine Shorts (drawn over the 3D frames).
window["wish1-q"] = function (tm, bg) {
  const C = tm.cues, L = tm.lines; BOIL = 0; g.filter = "saturate(1.22) contrast(1.04)"; g.drawImage(bg, 0, 0, 1080, 1920); g.filter = "none";
  const st = L.map(l => l.start - .1), n = v => Math.round(v).toLocaleString("en-GB");
  const big = (s, y, size, k = 1, col = "#fff") => { if (k <= 0) return; g.save(); g.translate(540, y); g.scale(k, k); g.font = `900 ${size}px "Inter Display", Inter`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; g.lineWidth = size * .2; g.strokeStyle = "rgba(12,12,16,.95)"; g.strokeText(s, 0, 0); g.fillStyle = col; g.fillText(s, 0, 0); g.restore(); };
  const p = t0 => pop((T - t0) / .22), crash = C.w_two + .12;
  if (T >= C.w_ten - .05 && T < crash + .5) { big("10 tonnes", 235, 142, p(C.w_ten - .05), GOLD); }
  if (T >= C.w_two - .35 && T < crash + .5) big("floor: built for 2", 365, 84, p(C.w_two - .35));
  const tb = C.w_bdimes - .75; if (T >= C.w_dime - .05 && T < tb) big("1 dime", 235, 150, p(C.w_dime - .05), GOLD); if (T >= tb && T < st[5]) big(n(1e10 * ease((T - tb) / (C.w_bdimes + .25 - tb))), 235, 116, 1, GOLD);
  if (T >= C.w_eiffel + .12 && T < L[5].end + .03) { big("22,680", 235, 170, p(C.w_eiffel + .12), GOLD); big("tonnes", 375, 96, p(C.w_eiffel + .22)); }
  if (T >= C.w_pack - .1 && T < C.w_prob - .05) big("10 kg", 235, 170, p(C.w_pack - .1), GOLD);
  const s0 = st[6] + .1, s1 = C.w_hk - .25; if (T >= s0 && T < s1) { const k = pop((T - s0) / .3) * (1 - ease((T - s1 + .2) / .2)); g.save(); g.translate(540, 250); g.scale(k, k); g.fillStyle = "#e62117"; g.beginPath(); g.roundRect(-250, -52, 500, 104, 52); g.fill(); g.fillStyle = "#fff"; g.font = "800 50px Inter"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("Subscribe", 0, 2); g.restore(); }
  L[0].chunks[0].start = Math.min(L[0].chunks[0].start, -.3);      // the question is already on the first picture
  caption(L, { font: "900 72px Inter", y: 1440 });
};
