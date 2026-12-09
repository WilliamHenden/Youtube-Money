import React, { useMemo } from "react";
import { AbsoluteFill } from "remotion";
import { geoContains, geoMercator, geoPath } from "d3-geo";
import { feature } from "topojson-client";
import world110 from "world-atlas/countries-110m.json";
import { glide, lerp, pop, rnd, useT } from "../lib/anim";
import { Body, C, F, Kicker, OilDrop, Rise, SceneCtx, Source, Template, clamp01, colour, ease, fmt, ink, prog, sub, useL, when } from "./kit";

/* =====================================================================================
   GRID         props: kicker, value (0-100, may be fractional, e.g. 1.5), color, cue (when the squares start filling),
                       fillDur, big (the number shown beside the grid, e.g. "78%"), bigCue, text (a line under it),
                       many (true: after filling, zoom out to a field of companies doing the same), manyText
   100 squares; `value` of them light up one by one. A fraction lights part of a square.
   ===================================================================================== */
const GridSquares: React.FC<{ size: number; lit: number; col: string; tone: "navy" | "cream"; gap?: number }> = ({ size, lit, col, tone, gap }) => {
  const g = gap ?? size * 0.012;
  const cell = (size - g * 9) / 10;
  const off = tone === "navy" ? "rgba(244,239,230,0.10)" : "rgba(14,26,43,0.09)";
  const rects: React.ReactNode[] = [];
  for (let i = 0; i < 100; i++) {
    const x = (i % 10) * (cell + g), y = Math.floor(i / 10) * (cell + g);
    const f = clamp01(lit - i);
    rects.push(<rect key={`o${i}`} x={x} y={y} width={cell} height={cell} rx={cell * 0.16} fill={off} />);
    if (f > 0) rects.push(<rect key={`l${i}`} x={x} y={y} width={cell * f} height={cell} rx={cell * 0.16} fill={col} />);
  }
  return <svg width={size} height={size} style={{ display: "block", overflow: "visible" }}>{rects}</svg>;
};

export const Grid: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const col = colour(p.color, C.yellow);
  const value: number = p.value;
  const at = when(s, p.cue, 0, 1, 0.6);
  const dur = p.fillDur ?? Math.min(2.6, Math.max(0.8, value / 34));
  const lit = value * prog(t, at, dur, ease.inOut);
  const bigAt = p.bigCue ? when(s, p.bigCue) : at;
  const size = l.tall ? 640 : 640;
  // zoom out to many companies
  const zAt = at + dur + 0.7;
  const z = p.many ? prog(t, zAt, 1.6, ease.inOut) : 0;
  const cols = l.tall ? 6 : 11, rows = l.tall ? 7 : 4;
  const mini = l.tall ? 130 : 128, mg = l.tall ? 26 : 24;
  const fieldW = cols * mini + (cols - 1) * mg, fieldH = rows * mini + (rows - 1) * mg;
  const fx0 = l.cx - fieldW / 2, fy0 = l.y0 + 70 + (l.h - 70 - fieldH) / 2;
  const cc = Math.floor(cols / 2), cr = Math.floor(rows / 2);
  const homeX = l.tall ? l.cx - size / 2 : l.x0 + 40, homeY = l.tall ? l.y0 + 110 : l.cy - size / 2 + 30;
  const slotX = fx0 + cc * (mini + mg), slotY = fy0 + cr * (mini + mg);
  const gs = lerp(size, mini, z);
  const gx = lerp(homeX, slotX, z), gy = lerp(homeY, slotY, z);
  const gridOn = pop(t, fps, s.t0 + 0.15, { damping: 18 });
  return (
    <AbsoluteFill>
      {p.kicker && (
        <div style={{ position: "absolute", left: l.x0, top: l.y0 - 20, width: l.w, textAlign: l.tall ? "center" : "left", opacity: 1 - z }}>
          <Rise at={s.t0 + 0.25} from="down" dist={24}><Kicker>{p.kicker}</Kicker></Rise>
        </div>
      )}
      {p.many && z > 0 && (
        <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }} width={l.W} height={l.H}>
          {Array.from({ length: cols * rows }).map((_, k) => {
            const c = k % cols, r = Math.floor(k / cols);
            if (c === cc && r === cr) return null;
            const d = Math.hypot(c - cc, (r - cr) * 1.3);
            const o = clamp01(z * 2.2 - d * 0.22);
            if (o <= 0) return null;
            const litK = value * prog(t, zAt + 0.5 + d * 0.12, 0.6);
            return (
              <g key={k} transform={`translate(${fx0 + c * (mini + mg)},${fy0 + r * (mini + mg)})`} opacity={o}>
                <GridSquares size={mini} lit={litK} col={col} tone={s.tone} gap={2} />
              </g>
            );
          })}
        </svg>
      )}
      <div style={{ position: "absolute", left: gx, top: gy, transform: `scale(${gridOn})`, transformOrigin: "50% 50%", filter: z < 0.5 ? `drop-shadow(0 18px 40px rgba(0,0,0,${s.tone === "navy" ? 0.35 : 0.12}))` : undefined }}>
        <GridSquares size={gs} lit={lit} col={col} tone={s.tone} gap={lerp(size * 0.012, 2, z)} />
      </div>
      <div
        style={{
          position: "absolute", left: l.tall ? l.x0 : l.x0 + size + 130, top: l.tall ? l.y0 + 110 + size + 60 : l.cy - 150, width: l.tall ? l.w : l.x1 - (l.x0 + size + 130),
          textAlign: l.tall ? "center" : "left", opacity: 1 - z,
        }}
      >
        {p.big && (
          <Rise at={bigAt} from="scale">
            <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 190 : 210, lineHeight: 0.95, letterSpacing: -4, color: col, fontVariantNumeric: "tabular-nums" }}>{p.big}</div>
          </Rise>
        )}
        {p.text && <Rise at={bigAt + 0.3} style={{ marginTop: 22 }}><Body tone={s.tone} size={l.tall ? 46 : 50} style={{ color: ink(s.tone), fontWeight: 700, maxWidth: 820 }}>{p.text}</Body></Rise>}
      </div>
      {p.many && p.manyText && (
        <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.y1 - 10, textAlign: "center", opacity: prog(t, zAt + 1.0, 0.6) }}>
          <Body tone={s.tone} size={l.tall ? 42 : 44} style={{ color: ink(s.tone), fontWeight: 700 }}>{p.manyText}</Body>
        </div>
      )}
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   DOCUMENT     props: kicker, org (letterhead), orgSub, to, date, dateCue, quote (the sentence shown), highlight (the part
                       marked as it is read), cue (when the quote types out), highlightCue, before, after (number of
                       blurred lines around the quote), note (small print under the page, e.g. "Extract, in English")
   A typed page on a desk. Only the sourced sentence is legible; the rest is deliberately blurred.
   ===================================================================================== */
export const Doc: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const pageW = l.tall ? 900 : 1060, pageH = l.tall ? 1060 : 800;
  const px = l.cx - pageW / 2, py = l.tall ? l.y0 + 40 : l.y0 - 40;
  const mono = "'Liberation Mono', 'Courier New', 'DejaVu Sans Mono', monospace";
  const inAt = s.t0 + 0.1;
  const g = glide(t, fps, inAt, { damping: 24, stiffness: 80 });
  const qAt = when(s, p.cue, 0, 1, 2.5);
  const quote: string = p.quote;
  const typed = Math.round(quote.length * prog(t, qAt, Math.min(2.4, quote.length / 45), ease.lin));
  const hAt = p.highlightCue ? when(s, p.highlightCue) : qAt + 2.4;
  const hp = prog(t, hAt, 0.55, ease.out);
  const hi: string = p.highlight ?? "";
  const hIdx = hi ? quote.indexOf(hi) : -1;
  const shown = quote.slice(0, typed);
  // the camera leans in on the quote once it is highlighted
  const lean = prog(t, hAt - 0.2, 1.8, ease.inOut);
  const dateAt = p.dateCue ? when(s, p.dateCue) : s.t0 + 0.8;
  const blur = (n: number, seed: string) =>
    Array.from({ length: n }).map((_, i) => (
      <div key={seed + i} style={{ height: 22, margin: "16px 0", width: `${72 + rnd(seed + i) * 26}%`, borderRadius: 6, background: "rgba(40,36,30,0.16)", filter: "blur(1.5px)" }} />
    ));
  const ink2 = "#28241E";
  const quoteFs = l.tall ? 40 : 38;
  return (
    <AbsoluteFill style={{ transform: `scale(${1 + lean * 0.12})`, transformOrigin: `50% ${l.tall ? 58 : 62}%` }}>
      {p.kicker && (
        <div style={{ position: "absolute", left: l.x0, top: l.tall ? l.y0 - 60 : 40, width: l.w, textAlign: l.tall ? "center" : "left", opacity: 1 - lean }}>
          <Rise at={s.t0 + 0.25} from="down" dist={24}><Kicker color={C.amber}>{p.kicker}</Kicker></Rise>
        </div>
      )}
      <div
        style={{
          position: "absolute", left: px, top: py, width: pageW, height: pageH, background: "#FBF8F1", borderRadius: 6,
          boxShadow: "0 30px 70px rgba(60,40,10,0.28), 0 2px 0 rgba(0,0,0,0.05)", padding: "70px 86px", boxSizing: "border-box",
          transform: `translateY(${(1 - g) * 140}px) rotate(${-1.6 + (1 - g) * -3}deg)`, opacity: clamp01((t - inAt) * 5), fontFamily: mono, color: ink2,
          backgroundImage: "radial-gradient(1200px 600px at 30% 10%, rgba(255,255,255,0.9), rgba(236,228,211,0.55))",
        }}
      >
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start" }}>
          <div>
            <div style={{ fontSize: 30, fontWeight: 700, letterSpacing: 3 }}>{p.org}</div>
            {p.orgSub && <div style={{ fontSize: 22, marginTop: 6, opacity: 0.7 }}>{p.orgSub}</div>}
          </div>
          {p.date && (
            <div style={{ transform: `rotate(-8deg) scale(${pop(t, fps, dateAt)})`, opacity: t < dateAt ? 0 : 0.85, border: `5px solid ${C.red}`, color: C.red, fontSize: 52, fontWeight: 700, padding: "4px 20px", borderRadius: 8, fontFamily: mono }}>{p.date}</div>
          )}
        </div>
        <div style={{ height: 3, background: ink2, opacity: 0.6, margin: "26px 0 30px" }} />
        {p.to && <div style={{ fontSize: 26, marginBottom: 18 }}>{p.to}</div>}
        {blur(p.before ?? 3, "b")}
        <div style={{ fontSize: quoteFs, lineHeight: 1.45, margin: "26px 0", minHeight: quoteFs * 1.45 * 3 }}>
          {hIdx >= 0 && typed > hIdx ? (
            <>
              {shown.slice(0, hIdx)}
              <span style={{ backgroundImage: `linear-gradient(90deg, ${C.yellow}DD ${hp * 100}%, transparent ${hp * 100}%)`, padding: "0 4px", borderRadius: 4 }}>{shown.slice(hIdx, hIdx + hi.length)}</span>
              {shown.slice(hIdx + hi.length)}
            </>
          ) : shown}
          {typed > 0 && typed < quote.length && <span style={{ opacity: Math.floor(t * 4) % 2 ? 1 : 0.2 }}>▍</span>}
        </div>
        {blur(p.after ?? 2, "a")}
      </div>
      {p.note && (
        <div style={{ position: "absolute", right: l.W - l.x1, top: l.tall ? l.y0 - 60 : 56, textAlign: "right", opacity: prog(t, qAt, 0.6) * (1 - lean) }}>
          <Body tone={s.tone} size={23}>{p.note}</Body>
        </div>
      )}
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   GROWTH       props: kicker, unit, from {label, value, text}, to {label, value, text}, part {value, label, cue, text},
                       rest (label for the part of the big bar that isn't `part`), source
   Two bars: a tiny start and a huge "now", which then fills partly in gold (the share that is earnings).
   ===================================================================================== */
export const Growth: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const top = l.tall ? 120 : 110;
  const areaTop = l.y0 + top, areaBot = l.y1 - 90;
  const areaH = areaBot - areaTop;
  const max = p.to.value;
  const growAt = s.t0 + 1.2, growDur = 3.2;
  const gp = prog(t, growAt, growDur, ease.inOut);
  const partAt = when(s, p.part.cue);
  const pp = prog(t, partAt, 1.1, ease.inOut);
  const bw = l.tall ? 280 : 300;
  const xA = l.tall ? l.x0 + 60 : l.x0 + 160, xB = l.tall ? l.x1 - bw - 60 : l.x0 + 160 + bw + 260;
  const hB = areaH * gp, hA = Math.max(6, areaH * (p.from.value / max));
  const hPart = areaH * (p.part.value / max) * pp;
  const lab = (x: number, y: number, big: string, small: string, col: string, at: number, align: "left" | "center" = "center", w = bw) => (
    <div style={{ position: "absolute", left: x, top: y, width: w, textAlign: align, opacity: clamp01((t - at) * 4) }}>
      <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 56 : 62, color: col, fontVariantNumeric: "tabular-nums", lineHeight: 1 }}>{big}</div>
      <Body tone={s.tone} size={l.tall ? 28 : 28} style={{ marginTop: 8 }}>{small}</Body>
    </div>
  );
  const baseCol = s.tone === "navy" ? C.navy3 : C.cream3;
  const sideX = xB + bw + 50;
  return (
    <AbsoluteFill>
      {p.kicker && (
        <div style={{ position: "absolute", left: l.x0, top: l.y0 - 20, width: l.w, textAlign: l.tall ? "center" : "left" }}>
          <Rise at={s.t0 + 0.25} from="down" dist={24}><Kicker>{p.kicker}</Kicker></Rise>
        </div>
      )}
      <div style={{ position: "absolute", left: l.x0, width: l.w, top: areaBot, height: 3, background: s.tone === "navy" ? "rgba(244,239,230,0.2)" : "rgba(14,26,43,0.15)" }} />
      {/* start bar */}
      <div style={{ position: "absolute", left: xA, top: areaBot - hA, width: bw, height: hA, borderRadius: "8px 8px 2px 2px", background: C.yellow, opacity: prog(t, s.t0 + 0.4, 0.4), boxShadow: `0 0 30px ${C.yellow}88` }} />
      {lab(xA, areaBot - hA - 150, p.from.display ?? fmt(p.from.value), p.from.text, C.yellow, s.t0 + 0.5)}
      <div style={{ position: "absolute", left: xA, width: bw, top: areaBot + 18, textAlign: "center", fontFamily: F.body, fontWeight: 800, fontSize: 34, color: ink(s.tone) }}>{p.from.label}</div>
      {/* now bar */}
      <div style={{ position: "absolute", left: xB, top: areaBot - hB, width: bw, height: hB, borderRadius: "16px 16px 4px 4px", background: baseCol, overflow: "hidden", boxShadow: "0 20px 44px rgba(0,0,0,0.25)" }}>
        <div style={{ position: "absolute", left: 0, bottom: 0, width: "100%", height: hPart, background: C.yellow }} />
      </div>
      <div style={{ position: "absolute", left: xB - 60, width: bw + 120, top: Math.min(areaBot - hB - 80, areaBot - 80), textAlign: "center", fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 56 : 64, color: ink(s.tone), fontVariantNumeric: "tabular-nums", opacity: clamp01((t - growAt) * 3) }}>
        {fmt(max * gp)}
      </div>
      <div style={{ position: "absolute", left: xB - 40, width: bw + 80, top: areaBot + 18, textAlign: "center", fontFamily: F.body, fontWeight: 800, fontSize: 34, color: ink(s.tone) }}>{p.to.label}</div>
      {p.unit && <div style={{ position: "absolute", left: l.x0, top: l.y0 + 40, width: l.w, textAlign: l.tall ? "center" : "left", opacity: prog(t, s.t0 + 0.6, 0.5) }}><Body tone={s.tone} size={30}>{p.unit}</Body></div>}
      {!l.tall && (
        <>
          {lab(sideX, areaBot - hPart / Math.max(pp, 0.001) * 0.5 - 50, p.part.display ?? fmt(p.part.value), p.part.text, C.yellow, partAt + 0.5, "left", l.x1 - sideX)}
          {p.rest && lab(sideX, areaBot - areaH + 10, "", p.rest, ink(s.tone), partAt + 1.0, "left", l.x1 - sideX)}
        </>
      )}
      {l.tall && lab(l.x0, l.y1 - 20, p.part.display ?? fmt(p.part.value), p.part.text, C.yellow, partAt + 0.5, "center", l.w)}
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   SCALE MAP    props: kicker, count (the number the counter climbs to), countSuffix, countText, dots (how many points),
                       countries [[Natural Earth name, weight, [lonMin, latMin, lonMax, latMax]?]], exclude (a country shown
                       dark and labelled, e.g. Norway), note
   A dark world; points light up country by country while a counter climbs; the camera pulls back slowly.
   Point density is illustrative unless the weights come from a sourced holdings list.
   ===================================================================================== */
type Feat = { properties: { name: string }; geometry: any; type: "Feature" };
const WORLD: Feat[] = (feature(world110 as any, (world110 as any).objects.countries) as any).features;

export const ScaleMap: Template = ({ s }) => {
  const l = useL();
  const { t } = useT();
  const p = s.props;
  const n: number = p.dots ?? 1400;
  const { paths, dots, ex } = useMemo(() => {
    const pr = geoMercator().center([12, 30]).scale(l.W / ((330 * Math.PI) / 180)).translate([l.W / 2, l.tall ? l.H * 0.45 : l.H * 0.52]);
    const path = geoPath(pr);
    const shapes = WORLD.filter((f) => f.properties.name !== "Antarctica").map((f) => ({ name: f.properties.name, d: path(f as any) ?? "" }));
    const list: [string, number, number[]?][] = p.countries;
    const total = list.reduce((a, c) => a + c[1], 0);
    const pts: { x: number; y: number; k: number; o: number }[] = [];
    list.forEach(([name, w, box], ci) => {
      const f = WORLD.find((q) => q.properties.name === name);
      if (!f) throw new Error(`ScaleMap: no country called "${name}" in Natural Earth`);
      const [b0, b1] = box ? [[box[0], box[1]], [box[2], box[3]]] : (geoPath().bounds(f as any) as any);
      const want = Math.max(3, Math.round((w / total) * n));
      let got = 0, tries = 0;
      while (got < want && tries < want * 60) {
        tries++;
        const lon = lerp(b0[0], b1[0], rnd(`${name}x${tries}`)), lat = lerp(b0[1], b1[1], rnd(`${name}y${tries}`));
        if (!geoContains(f as any, [lon, lat])) continue;
        const xy = pr([lon, lat])!;
        pts.push({ x: xy[0], y: xy[1], k: ci, o: rnd(`${name}o${tries}`) });
        got++;
      }
    });
    const exF = p.exclude ? WORLD.find((q) => q.properties.name === p.exclude) : undefined;
    return { paths: shapes, dots: pts, ex: exF ? { d: path(exF as any) ?? "", c: path.centroid(exF as any) } : undefined };
  }, [l.W, l.H]);
  const start = s.t0 + 0.4, span = Math.max(3, s.t1 - s.t0 - 2.6);
  const nC = (p.countries as any[]).length;
  const appear = (d: { k: number; o: number }) => start + (d.k / nC) * span * 0.8 + d.o * span * 0.35;
  const shownFrac = dots.filter((d) => t >= appear(d)).length / dots.length;
  const pull = prog(t, s.t0, s.t1 - s.t0, ease.inOut);
  const scale = lerp(1.55, 1.0, pull);
  const count = Math.round((p.count ?? 7000) * clamp01(shownFrac * 1.02));
  return (
    <AbsoluteFill style={{ background: `radial-gradient(1400px 800px at 50% 45%, ${C.navy2}, ${C.navy})` }}>
      <AbsoluteFill style={{ transform: `scale(${scale})`, transformOrigin: "47% 40%" }}>
        <svg width={l.W} height={l.H} style={{ position: "absolute", left: 0, top: 0 }}>
          {paths.map((c) => <path key={c.name} d={c.d} fill={C.navy3} opacity={0.55} stroke={C.navy} strokeWidth={1} />)}
          {ex && <path d={ex.d} fill={C.navy2} stroke={C.muted} strokeWidth={1.5} strokeDasharray="4 4" opacity={prog(t, s.t0 + 0.8, 0.6)} />}
          {dots.map((d, i) => {
            const a = appear(d);
            if (t < a) return null;
            const q = clamp01((t - a) * 3);
            const flash = 1 - clamp01((t - a) * 1.6);
            return <circle key={i} cx={d.x} cy={d.y} r={2.4 + flash * 3.5} fill={flash > 0.3 ? C.white : C.yellow} opacity={0.35 + q * 0.6} />;
          })}
        </svg>
      </AbsoluteFill>
      {p.kicker && (
        <div style={{ position: "absolute", left: l.x0, top: l.y0 - 30, width: l.w, textAlign: l.tall ? "center" : "left" }}>
          <Rise at={s.t0 + 0.3} from="down" dist={24}><Kicker>{p.kicker}</Kicker></Rise>
        </div>
      )}
      <div style={{ position: "absolute", left: l.tall ? 0 : l.x0, width: l.tall ? l.W : undefined, bottom: l.tall ? l.H - l.y1 + 40 : 210, textAlign: l.tall ? "center" : "left", opacity: prog(t, start, 0.5) }}>
        <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 150 : 170, color: C.white, letterSpacing: -3, lineHeight: 1, fontVariantNumeric: "tabular-nums", textShadow: "0 8px 40px rgba(0,0,0,0.6)" }}>
          {fmt(count)}{shownFrac >= 0.98 ? (p.countSuffix ?? "+") : ""}
        </div>
        {p.countText && <Body tone="navy" size={l.tall ? 40 : 42} style={{ color: C.cream, fontWeight: 700, marginTop: 6 }}>{p.countText}</Body>}
      </div>
      {p.note && <div style={{ position: "absolute", right: l.W - l.x1, top: l.tall ? l.y1 : 56, fontFamily: F.body, fontWeight: 500, fontSize: 22, color: C.muted, opacity: 0.85 }}>{p.note}</div>}
    </AbsoluteFill>
  );
};

/* =====================================================================================
   DRILL        props: cue (the moment the drill reaches the oil), label (the field's name), text, startDepth (0..1)
   A cross-section: a rig on the sea, the seabed's layers, and a drill going down until it strikes oil.
   ===================================================================================== */
export const Drill: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const W = l.W, H = l.H;
  const seaTop = H * (l.tall ? 0.22 : 0.2), bed = H * (l.tall ? 0.42 : 0.42), oilY = H * (l.tall ? 0.74 : 0.78);
  const rx = W * (l.tall ? 0.5 : 0.42);
  const hit = when(s, p.cue);
  const d0 = p.startDepth ?? 0.2;
  const dp = lerp(d0, 1, prog(t, s.t0, Math.max(0.6, hit - s.t0), ease.inOut));
  const tip = lerp(seaTop + 10, oilY - 30, dp);
  const struck = t >= hit;
  const burst = struck ? clamp01((t - hit) * 1.4) : 0;
  const pulse = struck ? 0.5 + 0.5 * Math.sin((t - hit) * 6) : 0;
  const layers = [
    { y: bed, c: "#3A3326" }, { y: bed + (oilY - bed) * 0.28, c: "#4A3F2C" }, { y: bed + (oilY - bed) * 0.55, c: "#3D3528" },
    { y: bed + (oilY - bed) * 0.8, c: "#524531" }, { y: oilY + 70, c: "#3A3226" },
  ];
  const wave = (y: number, amp: number, ph: number) => {
    let d = `M0,${y}`;
    for (let x = 0; x <= W; x += 40) d += ` L${x},${(y + Math.sin(x / 180 + ph) * amp).toFixed(1)}`;
    return d + ` L${W},${H} L0,${H} Z`;
  };
  const labelPop = pop(t, fps, hit + 0.15);
  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg, ${C.navy} 0%, ${C.navy2} 100%)` }}>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#24507F" /><stop offset="1" stopColor="#12304F" /></linearGradient>
          <radialGradient id="oil" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor={C.yellow} stopOpacity={0.95} /><stop offset="0.6" stopColor={C.amber} stopOpacity={0.85} /><stop offset="1" stopColor="#1A1209" stopOpacity={0.95} /></radialGradient>
        </defs>
        <path d={wave(seaTop, 6, t * 1.2)} fill="url(#sea)" />
        {layers.map((ly, i) => <path key={i} d={wave(ly.y, 14 + i * 3, i * 1.7)} fill={ly.c} />)}
        {/* the reservoir */}
        <ellipse cx={rx + 60} cy={oilY} rx={W * 0.2} ry={56} fill={struck ? "url(#oil)" : "#1C150D"} opacity={struck ? 0.75 + burst * 0.25 : 0.85} />
        {struck && <ellipse cx={rx + 60} cy={oilY} rx={W * 0.2 + pulse * 30} ry={56 + pulse * 14} fill="none" stroke={C.yellow} strokeWidth={4} opacity={0.6 * (1 - burst * 0.5)} />}
        {/* drill string */}
        <line x1={rx} y1={seaTop - 40} x2={rx} y2={tip} stroke={C.cream} strokeWidth={7} />
        <polygon points={`${rx - 14},${tip - 6} ${rx + 14},${tip - 6} ${rx},${tip + 22}`} fill={C.cream} />
        {/* the rig */}
        <g transform={`translate(${rx},${seaTop})`}>
          <rect x={-110} y={-44} width={220} height={22} fill={C.cream2} rx={4} />
          <rect x={-90} y={-22} width={14} height={40} fill={C.cream3} /><rect x={76} y={-22} width={14} height={40} fill={C.cream3} />
          <path d="M-36,-44 L0,-190 L36,-44 Z" fill="none" stroke={C.cream} strokeWidth={6} />
          <path d="M-24,-90 L24,-90 M-14,-136 L14,-136" stroke={C.cream} strokeWidth={4} />
        </g>
        {/* oil rising up the pipe once struck */}
        {struck && <line x1={rx} y1={tip} x2={rx} y2={lerp(tip, seaTop - 40, clamp01((t - hit) * 0.9))} stroke={C.yellow} strokeWidth={9} strokeLinecap="round" />}
        <text x={W * 0.06} y={seaTop + 50} fontFamily={F.body} fontWeight={700} fontSize={26} fill={C.cream} opacity={0.55}>{p.sea ?? "North Sea"}</text>
        <text x={W * 0.06} y={bed + 60} fontFamily={F.body} fontWeight={700} fontSize={26} fill={C.cream} opacity={0.45}>Seabed</text>
      </svg>
      {p.label && (
        <div style={{ position: "absolute", left: l.tall ? 0 : rx + W * 0.2 + 120, width: l.tall ? W : undefined, top: l.tall ? oilY + 110 : oilY - 120, textAlign: l.tall ? "center" : "left", opacity: struck ? 1 : 0, transform: `scale(${labelPop})`, transformOrigin: "0% 50%" }}>
          <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: (l.tall ? 120 : 130) * (String(p.label).length > 9 ? 0.62 : 1), color: C.yellow, letterSpacing: -2, lineHeight: 1, textShadow: `0 0 40px ${C.yellow}66` }}>{p.label}</div>
          {p.text && <Body tone="navy" size={38} style={{ color: C.cream, marginTop: 10 }}>{p.text}</Body>}
        </div>
      )}
      <Source s={s} />
    </AbsoluteFill>
  );
};

/** A ring that fills to a share, with the share written inside. Used on top of photos (props.badge on `photo`). */
export const ShareRing: React.FC<{ value: number; at: number; label?: string; size: number }> = ({ value, at, label, size }) => {
  const { t, fps } = useT();
  const g = prog(t, at + 0.2, 1.0, ease.inOut);
  const pp = pop(t, fps, at);
  const r = size / 2 - 16, c = 2 * Math.PI * r;
  if (t < at) return null;
  return (
    <div style={{ transform: `scale(${pp})`, display: "flex", alignItems: "center", gap: 28 }}>
      <svg width={size} height={size} style={{ filter: "drop-shadow(0 10px 30px rgba(0,0,0,0.55))" }}>
        <circle cx={size / 2} cy={size / 2} r={r + 10} fill="rgba(9,18,30,0.72)" />
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="rgba(244,239,230,0.22)" strokeWidth={22} />
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke={C.yellow} strokeWidth={22} strokeDasharray={`${c * value * g} ${c}`} transform={`rotate(-90 ${size / 2} ${size / 2})`} strokeLinecap="butt" />
        <text x={size / 2} y={size / 2 + size * 0.1} textAnchor="middle" fontFamily={F.head} fontWeight={900} fontSize={size * 0.27} fill={C.white}>{Math.round(value * 100 * g)}%</text>
      </svg>
      {label && <div style={{ fontFamily: F.head, fontWeight: 800, fontSize: 46, color: C.white, textShadow: "0 4px 20px rgba(0,0,0,0.7)", whiteSpace: "nowrap", lineHeight: 1.1 }}>{label}</div>}
    </div>
  );
};

export { OilDrop, sub };
