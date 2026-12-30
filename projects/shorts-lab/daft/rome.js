// "In the year 193, the Roman Empire was sold at an auction." Eight little scenes, timed to the narration's cue words.
window.rome = function (tm) {
  const C = tm.cues, L = tm.lines, st = L.map(l => l.start - .12); st[0] = -1; const real = T; T = Math.floor(real * 12) / 12;   // poses move 12 times a second
  let i = 0; while (i < 7 && real >= st[i + 1]) i++; const u = T - Math.max(0, st[i]);
  BOIL = Math.floor(real * 7) % 4; SEED = 0; const shake = (t0, a = 16, d = .35) => { const k = real - t0; if (k > 0 && k < d) g.translate((hash(Math.floor(real * 24)) - .5) * a * 2 * (1 - k / d), (hash(Math.floor(real * 24) + 9) - .5) * a * 2 * (1 - k / d)); };
  g.save(); g.translate(0, 80);
  const guard = o => guy({ helmet: true, robe: RED, ...o });
  const didius = o => guy({ seed: 9, hw: 150, hh: 138, belly: 46, hair: "#8b8b8b", robe: "#f2ead6", ...o });
  const colosseum = (x, y, s) => at(x, y, s, 0, () => { line([[-190, 0], [-196, -150], [-150, -190], [60, -214], [110, -160], [190, -140], [196, 0]], { fill: "#ecd9ae", w: 8 }); for (let r = 0; r < 2; r++) for (let k = 0; k < 6; k++) line([[-160 + k * 58, -22 - r * 72], [-160 + k * 58, -58 - r * 72], [-143 + k * 58, -72 - r * 72], [-126 + k * 58, -58 - r * 72], [-126 + k * 58, -22 - r * 72]], { w: 6, fill: "#a98f5e", off: 0 }); });
  const cypress = (x, y, s) => at(x, y, s, 0, () => { line([[0, 0], [0, -40]], { w: 10 }); line([[-34, -40], [-26, -170], [0, -260], [26, -170], [34, -40]], { fill: GREEN, close: true, w: 8 }); });
  // The auction itself: the first picture, and the last one too, so the Short runs round in a circle
  const auction = (drop, bang, sway) => {
    paper(); colosseum(210, 1112, 1.0); cypress(900, 1114, 1.2); cypress(985, 1116, .9); ground();
    guard({ x: 545, y: 1010, s: 1.32, seed: 4, mood: bang ? 1 : 0, talk: bang, arms: [.7, bang ? 1.0 : 2.7], look: [0, .1] });
    const hx = bang ? 720 : 742, hy = bang ? 912 : 700; at(hx, hy, 1, bang ? 1.2 : -.35, () => { line([[0, 40], [0, -40]], { w: 13, col: "#7a4a22" }); box(-54, -92, 108, 56, { fill: "#a9682f" }); });
    box(300, 930, 480, 196, { fill: "#b9793f" }); box(276, 900, 528, 44, { fill: "#d5975a" }); text("LOT 1", 540, 1040, 88, { col: "#fff", out: 14, outCol: INK });
    if (bang) for (let k = 0; k < 7; k++) { const a = -2.7 + k * .37; line([[740 + Math.cos(a) * 80, 890 + Math.sin(a) * 60], [740 + Math.cos(a) * 140, 890 + Math.sin(a) * 110]], { w: 11, col: RED }); }
    at(540, 345 - 620 * (1 - drop), 1, sway, () => { line([[-330, -170], [-300, -420]], { w: 8 }); line([[330, -170], [300, -420]], { w: 8 }); box(-430, -175, 860, 330, { fill: "#fff", w: 13 }); text("ROMAN EMPIRE", 0, -92, 92); text("FOR SALE", 0, 44, 152, { col: RED, rot: -.02 }); });
  };
  if (i === 0) { shake(C.r_auction + .12, 22); const b = T > C.r_auction + .1, z = 1 + .05 * ease(real / 3.5); g.translate(540, 700); g.scale(z, z); g.translate(-540, -700); auction(1, b && T < C.r_auction + .75, .03 * Math.sin(T * 3.2) * clamp(T));
    // the bidders' hands go up
    [[118, 1.0, BLUE], [962, 1.35, GREEN], [30, 1.75, GOLD], [1050, 2.15, "#f29bb4"], [205, 2.5, PURPLE]].forEach(([x, t, c], k) => { const h = pop((T - t) / .3) * (300 + 60 * hash(k)), y = 1290 - h, w = 8 * Math.sin(T * 9 + k); if (T > t) { line([[x, 2100], [x + w * .5, y + 120], [x + w, y + 30]], { w: 34, col: INK }); line([[x, 2100], [x + w * .5, y + 120], [x + w, y + 40]], { w: 20, col: c }); for (let f = -2; f <= 2; f++) line([[x + w + f * 10, y], [x + w + f * 17, y - 48 + 5 * Math.abs(f)]], { w: 10 }); blob(x + w, y + 6, 36, 34, { fill: SKIN, w: 9, off: 0 }); } }); }
  else if (i === 1) {
    shake(C.r_killed, 20); paper("#f6e6f2"); ground(); const k = C.r_killed, dead = T >= k, inn = ease((T - st[1] - .5) / .7);
    // columns
    for (const x of [90, 990]) { box(x - 46, 330, 92, 780, { fill: "#fff" }); box(x - 72, 290, 144, 44, { fill: "#fff" }); for (const d of [-18, 14]) line([[x + d, 350], [x + d, 1090]], { w: 5, col: "#c9c0b4" }); }
    const f = dead ? pop((T - k) / .4) : 0;
    if (dead) guy({ x: 700, y: 1112 - 104 * f, s: 1.05, seed: 6, robe: PURPLE, beard: "#d6d6d6", mood: 4, rot: -1.5 * f, arms: [2.2, 1.9] });
    else guy({ x: 540, y: 1116, s: 1.25, seed: 6, robe: PURPLE, beard: "#d6d6d6", laurel: true, mood: inn > .6 ? 2 : 3, arms: [.5, 2.5 + .3 * Math.sin(T * 9)], look: [inn > .6 ? Math.sin(T * 12) : 0, 0] });
    if (dead) { at(540 + 210 * clamp((T - k) / .7), 700 - Math.sin(clamp((T - k) / .7) * 3.1) * 300 + 390 * clamp((T - k) / .7), 1, (T - k) * 6 * (T - k < .7 ? 1 : 0), () => { blob(0, 0, 74, 28, { w: 13, col: GREEN }); }); }
    const poke = T > k - .1 && T < k + .3 ? 60 : 0, back = dead ? 40 * ease((T - k - .3) / .4) : 0, rich = T >= C.r_worth - .55;
    guard({ x: lerp(-260, 255, inn) + poke - back, y: 1124, s: 1.12, seed: 2, mood: rich ? 0 : dead ? 0 : 1, sword: true, swordRot: dead ? 2.9 : 1.35, arms: [.5, dead ? .4 : 1.5], walk: inn < 1 ? T * 16 : null, eyes: rich ? "coins" : null, look: [1, 0] });
    guard({ x: lerp(1340, 830, inn) - poke + back, y: 1124, s: 1.12, flip: -1, seed: 3, mood: rich ? 0 : dead ? 0 : 1, sword: true, swordRot: dead ? 2.9 : 1.35, arms: [.5, dead ? .4 : 1.5], walk: inn < 1 ? T * 16 : null, eyes: rich ? "coins" : null, look: [1, 0] });
    if (T >= k && T < k + .7) at(540, 560, pop((T - k) / .2), -.1, () => { const p = []; for (let q = 0; q < 24; q++) { const r = q % 2 ? 150 : 250; p.push([Math.cos(q / 24 * 6.283) * r * 1.3, Math.sin(q / 24 * 6.283) * r * .8]); } poly(p, { fill: GOLD, w: 12 }); text("OOF", 0, 6, 150, { col: RED, out: 16 }); });
    if (rich) at(540, 420, pop((T - C.r_worth + .55) / .25), 0, () => { blob(0, 0, 230, 120, { fill: "#fff", w: 10 }, .2, 8); coin(-90, 0, 52); text("= ?", 70, 4, 120); });
  } else if (i === 2) {
    paper("#dff0fb"); shake(C.r_shout, 9, 1.6);
    const sh = T >= C.r_shout - .1; for (const [x, s, k] of [[220, 1.0, 2], [545, 1.12, 4], [865, 1.0, 3]]) guard({ x, y: 855 + 6 * Math.sin(T * 9 + k), s, seed: k, mood: sh ? 1 : 0, talk: sh, arms: sh ? [2.6, 2.6] : [.5, .5], look: [Math.sin(T * 2 + k), .4], tilt: sh ? .1 * Math.sin(T * 12 + k) : 0 });
    const p = [[-30, 780]]; for (let k = 0; k < 5; k++) { const x = 20 + k * 230; p.push([x, 780], [x, 700], [x + 110, 700], [x + 110, 780]); } p.push([1110, 780], [1110, 1210], [-30, 1210]); poly(p, { fill: "#d9b48a", w: 11 });
    for (let r = 0; r < 5; r++) { line([[-10, 850 + r * 82], [540, 852 + r * 82], [1090, 850 + r * 82]], { w: 5, col: "#9d7a52" }); for (let k = 0; k < 5; k++) { const x = 90 + k * 235 + (r % 2) * 110; line([[x, 852 + r * 82 - (r ? 82 : 62)], [x, 850 + r * 82]], { w: 5, col: "#9d7a52" }); } }
    const d = pop((T - st[2] - .7) / .4); if (T > st[2] + .7) { g.save(); g.beginPath(); g.rect(0, 806, 1080, 420); g.clip(); at(540, 1004 - 420 * (1 - d), 1, -.015, () => { box(-400, -170, 800, 330, { fill: "#fff", w: 11 }); text("1 EMPIRE", 0, -92, 118, { col: RED }); text("one previous owner", 0, 12, 74, { font: "Hand" }); text("(dead)", 0, 96, 74, { font: "Hand" }); }); g.restore(); }
    if (sh) for (const [x, q] of [[80, -2.6], [390, -1.9], [720, -1.3], [1000, -.6]]) for (let k = 0; k < 3; k++) { const a = q + (k - 1) * .25, r = 60 + 26 * ((T * 5 + k) % 1); line([[x + Math.cos(a) * r, 330 + Math.sin(a) * r], [x + Math.cos(a) * (r + 60), 330 + Math.sin(a) * (r + 60)]], { w: 11, col: RED }); }
  } else if (i === 3) {
    paper(); ground(); const s = T >= C.r_twenty - .15;
    guy({ x: 285, y: 1116, s: 1.35, seed: 12, hw: 96, hh: 142, robe: BLUE, hair: "#5a3a1c", mood: s ? 1 : 0, talk: T > st[3] + .2 && T < C.r_twenty + 1.5, arms: [.4, s ? 2.4 : .6], look: [1, 0] });
    for (const [x, k, sc] of [[740, 2, 1.1], [945, 3, 1.02]]) guard({ x, y: 1122, s: sc, flip: -1, seed: k, mood: 0, arms: [.5, 1.9 + .1 * Math.sin(T * 6 + k)], look: [.7, -.2], tilt: .07 * Math.sin(T * 3 + k) });
    bubble(450, 390, 370, 165, -190, 330, "20,000", 158, pop((T - C.r_twenty + .15) / .25));
    if (T > C.r_twenty + .9) bubble(850, 555, 150, 74, -10, 150, "hmm...", 72, pop((T - C.r_twenty - .9) / .2));
  } else if (i === 4) {
    const F = C.r_fingers - .35, X = C.r_twofive - .1; if (T < F) {
      paper(); ground(); const a = ease((T - st[4] - .15) / .55); shake(X, 26, .6); shake(st[4] + .6, 16);
      const hit = clamp((T - st[4] - .55) / .6); if (hit < 1) guy({ x: 285 + 900 * hit, y: 1116 - Math.sin(hit * 3) * 420, s: 1.2, seed: 12, hw: 96, hh: 142, robe: BLUE, hair: "#5a3a1c", mood: 2, rot: hit * 9, arms: [2.4, 2.4] });
      const Sx = T >= X; didius({ x: lerp(-330, 440, a), y: 1118, s: 1.62, walk: a < 1 ? T * 17 : null, mood: Sx ? 1 : 3, talk: Sx, arms: Sx ? [2.6, 2.6] : [.9, .7], look: [.8, 0], tilt: Sx ? .08 * Math.sin(T * 20) : 0 });
      if (!Sx && T > C.r_did - .1) { const k = pop((T - C.r_did + .1) / .25); at(600, 330, k, -.04, () => { box(-420, -92, 840, 176, { fill: GOLD, w: 11 }); text("DIDIUS JULIANUS", 0, -26, 80); text("(very rich)", 0, 46, 62, { font: "Hand" }); }); line([[600, 430], [560, 500], [540, 560]], { w: 11 }); line([[515, 525], [538, 566], [580, 540]], { w: 11 }); }
      if (Sx) at(540, 330, pop((T - X) / .22), -.05 + .02 * Math.sin(T * 25), () => text("25,000!!!", 0, 0, 205, { col: RED, out: 28 }));
    } else { paper(GOLD); shake(F, 10); const n = Math.min(25, 1 + Math.floor((T - F) * 34)); text("(not to scale)", 540, 210, 76, { font: "Hand" });
      at(540, 800, 1.05, .03 * Math.sin(T * 9), () => { line([[-74, 120], [-60, 420]], { w: 13 }); line([[74, 120], [60, 420]], { w: 13 }); for (let k = 0; k < n; k++) { const a = Math.PI * (1.12 - 1.24 * k / 24), r0 = 150, r1 = 400 + 34 * hash(k); const c = Math.cos(a), q = -Math.sin(a), px = -q * 21, py = c * 21; line([[c * r0 + px, q * r0 + py], [c * r1 + px * .9, q * r1 + py * .9], [c * (r1 + 34), q * (r1 + 34)], [c * r1 - px * .9, q * r1 - py * .9], [c * r0 - px, q * r0 - py]], { fill: SKIN, w: 8, off: 0 }); } blob(0, 0, 172, 165, { fill: SKIN, w: 12, off: 0 }, .05, 3); }); }
  } else if (i === 5) {
    paper("#fdf0c4"); shake(C.r_enough, 24); const P = T >= C.r_palace - .1, M = T >= C.r_whole - .1, R = T >= C.r_robe - .1;
    if (P) at(540, 1112, pop((T - C.r_palace + .1) / .3), 0, () => { box(-470, -430, 940, 430, { fill: "#fff" }); poly([[-510, -430], [0, -640], [510, -430]], { fill: "#f1dfb9", w: 11 }); for (let k = 0; k < 6; k++) box(-430 + k * 155, -412, 66, 412, { fill: "#f6efe0", w: 7 }); });
    ground();
    if (M) at(540, 250, pop((T - C.r_whole + .1) / .3), -.02, () => { box(-420, -200, 840, 390, { fill: "#a8d8f0", w: 12 }); line([[-370, -50], [-300, -160], [-120, -150], [40, -165], [220, -140], [360, -60], [350, 70], [220, 140], [40, 150], [-160, 140], [-330, 110]], { fill: RED, close: true, w: 9 }); line([[-250, 0], [-130, -50], [30, -46], [180, -30], [260, 20], [150, 56], [-40, 60], [-190, 48]], { fill: "#a8d8f0", close: true, w: 7, off: 0 }); line([[-50, -58], [-20, -20], [14, 14], [40, 8]], { w: 24, col: RED }); text("ALL OF IT", 0, -104, 72, { col: "#fff", out: 14, outCol: INK }); });
    didius({ x: 540, y: 1118, s: 1.22, laurel: R, robe: R ? PURPLE : "#f2ead6", mood: 3, arms: R ? [2.5 + .2 * Math.sin(T * 10), 2.5 + .2 * Math.sin(T * 10 + 1)] : [.7, .7], look: [Math.sin(T * 3) * .5, -.4], squash: 1 + .04 * Math.sin(T * 10) });
    if (T >= C.r_enough - .05 && T < C.r_robe - .1) at(540, 330, 2.2 - 1.2 * ease((T - C.r_enough + .05) / .16), -.16, () => { box(-330, -140, 660, 270, { fill: null, col: RED, w: 22 }); text("SOLD", 0, 0, 250, { col: RED }); });
    if (M) for (let k = 0; k < 40; k++) { const y = (hash(k) * 1300 + (T - C.r_whole) * (500 + 300 * hash(k + 7))) % 1250 - 60; at(hash(k + 3) * 1080, y, 1, T * 5 + k, () => { g.fillStyle = [RED, PURPLE, GOLD, BLUE, GREEN][k % 5]; g.fillRect(-12, -7, 24, 14); }); }
  } else if (i === 6) {
    if (T < C.r_army - .55) {
      paper("#e9e2f5"); ground(1010); const go = T > C.r_liked - .35; didius({ x: 540, y: 1008, s: 1.3, laurel: true, robe: PURPLE, mood: go ? 2 : 3, arms: go ? [1.2, 1.2] : [2.4, 2.5 + .3 * Math.sin(T * 10)], tilt: go ? .1 * Math.sin(T * 9) : 0, look: [go ? Math.sin(T * 9) : 0, 0] });
      for (let k = 0; k < 7; k++) { const f = clamp((T - C.r_liked + .5 - k * .19) / .32); if (f > 0) { const sx = 60 + k * 160, ex = 420 + hash(k) * 250, ey = 560 + hash(k + 5) * 300; if (f < 1) blob(lerp(sx, ex, f), lerp(1050, ey, f) - Math.sin(f * 3.14) * 180, 27, 25, { fill: RED, w: 7 }); else { blob(ex, ey, 46, 38, { fill: RED, w: 0, off: 0 }, .7, k + 2, 14); for (let q = 0; q < 4; q++) line([[ex + (q - 1.5) * 22, ey + 20], [ex + (q - 1.5) * 24, ey + 40 + 40 * hash(q + k)]], { w: 10, col: RED }); } } }
      const signs = [["BOO", RED, 110], ["SUBSCRIBE", RED, 540], ["NO", RED, 960]]; signs.forEach(([s, c, x], k) => { const y = 840 + 10 * Math.sin(T * 8 + k * 2) + (k === 1 ? 160 : 0), w = k === 1 ? 210 : 100; line([[x, y + 40], [x, y + 330]], { w: 12, col: "#7a4a22" }); box(x - w, y - 58, w * 2, 112, k === 1 ? { fill: RED, w: 10 } : { fill: "#fff", w: 10 }); text(s, x, y, k === 1 ? 70 : 84, { col: k === 1 ? "#fff" : INK }); });
      for (let k = 0; k < 9; k++) blob(40 + k * 128, 1195 + 12 * Math.sin(T * 9 + k * 1.7), 72, 84, { fill: ["#ffe9c7", "#f3d2ac", "#fff4df"][k % 3], w: 9 }, .16, k + 3);
    } else { const v = T - C.r_army + .55; paper("#ffd9a8"); shake(C.r_army - .55, 6, 9); g.fillStyle = "#ff9b54"; g.beginPath(); g.arc(700, 720, 220, 0, 7); g.fill();
      const hill = x => 1010 - 210 * Math.exp(-Math.pow((x - 660) / 420, 2)); const hp = []; for (let x = -40; x <= 1120; x += 116) hp.push([x, hill(x)]);
      for (let k = 11; k >= 1; k--) { const x = 1180 - v * 210 + k * 98; if (x < 1180) guard({ x, y: hill(x) + 8, s: .62, flip: -1, seed: (k % 4) + 2, mood: 1, walk: T * 13 + k, arms: [.8, 2.3], sword: true, swordRot: 0 }); }
      const gx = 1000 - v * 190; guy({ x: gx, y: hill(gx) + 10, s: 1.12, flip: -1, seed: 15, hw: 112, hh: 120, robe: "#33485e", beard: "#3a2a1c", hair: "#3a2a1c", mood: 1, walk: T * 11, arms: [.8, 2.4], sword: true, swordRot: 0 });
      line([...hp, [1130, 1230], [-50, 1230]], { fill: "#9cc26a", close: true, w: 10 }); didius({ x: 170, y: 1150, s: .85, laurel: true, robe: PURPLE, mood: 2, arms: [1.8, 1.8], look: [1, -.4], tilt: .06 * Math.sin(T * 22) }); }
  } else {
    const D = C.r_dead - .1, Z = C.r_again - 1.35; shake(D, 22); shake(C.r_again - .28, 20);
    if (T < D) { paper(); const n = Math.min(66, Math.floor(clamp((T - st[7]) / 1.35) * 66)); at(540, 640, 1, .02 * Math.sin(T * 20), () => { box(-300, -330, 600, 660, { fill: "#fff", w: 13 }); box(-300, -330, 600, 140, { fill: RED, w: 13 }); text("DAYS AS BOSS", 0, -258, 74, { col: "#fff" }); text(String(n), 0, 70, 380); for (const x of [-180, 180]) line([[x, -370], [x, -290]], { w: 18 }); }); ground(); }
    else if (T < Z) { paper("#d5dce6"); ground(); at(540, 1118, pop((T - D) / .28), 0, () => { line([[-230, 0], [-236, -390], [-150, -540], [0, -590], [150, -540], [236, -390], [230, 0]], { fill: "#b9c0c8", w: 13 }); text("DIDIUS", 0, -400, 104); text("66 days", 0, -290, 92, { font: "Hand" }); text("no refunds", 0, -190, 80, { font: "Hand" }); }); at(540 + 22 * Math.sin(T * 5), 470 - (T - D) * 90, .8, 0, () => { g.globalAlpha = .75; didius({ x: 0, y: 0, s: .8, robe: "#fff", mood: 4, arms: [2.3, 2.3] }); g.globalAlpha = 1; }); }
    else auction(T < C.r_again - .45 ? 0 : pop((T - C.r_again + .45) / .22), false, T < C.r_again - .3 ? 0 : .012 * Math.sin((T - tm.duration) * 3));
  }
  g.restore(); T = real; caption(L, { font: "900 68px Inter", y: 1378 });
};
