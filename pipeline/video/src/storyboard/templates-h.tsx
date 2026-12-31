import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { lerp, pop, rnd, useT } from "../lib/anim";
import { Body, C, F, Kicker, Rise, Source, Template, clamp01, ease, fmt, prog, useL, when } from "./kit";

/* Templates made for the Pepsi Riots video (December 2026): tvnumber, capspin, capflood, capsheet, workdays,
   capparts, billscale, notproven.
   No brand logos anywhere: the caps are plain gold. Wide (16:9) and tall (9:16) layouts. */

/* ---------- A crown cap, drawn from the inside (the number) or the outside (plain gold) ---------- */
const TEETH = 21;
const scallop = (r: number, depth: number) => {
  const pts: string[] = [];
  for (let i = 0; i <= TEETH * 12; i++) {
    const a = (i / (TEETH * 12)) * Math.PI * 2;
    const rr = r + depth * Math.cos(a * TEETH);
    pts.push(`${i ? "L" : "M"}${(rr * Math.cos(a)).toFixed(2)},${(rr * Math.sin(a)).toFixed(2)}`);
  }
  return pts.join(" ") + "Z";
};
const RIM = scallop(94, 5), RIM_IN = scallop(84, 3.5);
/** Shared gradients: put once inside each svg that draws caps. */
const CapDefs: React.FC = () => (
  <defs>
    <linearGradient id="capGold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#FFE9A8" /><stop offset="0.45" stopColor="#E0A52E" /><stop offset="1" stopColor="#7A4E0C" /></linearGradient>
    <linearGradient id="capGold2" x1="1" y1="1" x2="0" y2="0"><stop offset="0" stopColor="#FFE3A0" /><stop offset="0.5" stopColor="#B87C1C" /><stop offset="1" stopColor="#5E3A08" /></linearGradient>
    <radialGradient id="capLiner" cx="0.4" cy="0.35" r="0.8"><stop offset="0" stopColor="#FFFDF6" /><stop offset="0.7" stopColor="#EFE6D2" /><stop offset="1" stopColor="#C9BA98" /></radialGradient>
    <radialGradient id="capTop" cx="0.36" cy="0.3" r="0.85"><stop offset="0" stopColor="#FFF0BE" /><stop offset="0.4" stopColor="#E9B443" /><stop offset="1" stopColor="#8A5A10" /></radialGradient>
  </defs>
);
const Cap: React.FC<{ number?: string; outside?: boolean }> = ({ number = "349", outside }) => (
  <g>
    <path d={RIM} fill="url(#capGold)" />
    {outside ? <circle r={78} fill="url(#capTop)" /> : (
      <>
        <path d={RIM_IN} fill="url(#capGold2)" />
        <circle r={70} fill="#8D6420" />
        <circle r={67} fill="url(#capLiner)" />
        <text y={19} textAnchor="middle" style={{ fontFamily: F.head, fontWeight: 900, fontSize: 56, letterSpacing: -1.5 }} fill="#B3231B">{number}</text>
      </>
    )}
  </g>
);

/* =====================================================================================
   TVNUMBER     props: photo (an old television, face on), screen [x, y, w, h] as fractions of the photo, photoSize [w, h],
                       focusY (which height of the photo to centre, 0..1), number, cue (static clears and the number lands),
                       offCue (the set switches off), kicker, caption
   An old television in a dark room: static, then a number.
   ===================================================================================== */
export const TvNumber: Template = ({ s }) => {
  const l = useL();
  const { t, frame } = useT();
  const p = s.props;
  const [pw, ph] = p.photoSize ?? [4, 3];
  const sc = Math.max(l.W / pw, l.H / ph) * (l.tall ? 1.0 : 1);
  const w = pw * sc, h = ph * sc;
  const [sx, sy, sw, sh] = p.screen;
  const px = Math.min(0, Math.max(l.W - w, l.W / 2 - (sx + sw / 2) * w));
  const py = Math.min(0, Math.max(l.H - h, l.H * (l.tall ? 0.4 : 0.47) - (p.focusY ?? sy + sh / 2) * h));
  const at = p.on ? s.t0 - 1 : when(s, p.cue); // on: the number is already showing when the scene opens
  const on = prog(t, at, 0.18);
  const off = p.offCue ? prog(t, when(s, p.offCue), 0.25) : 0;
  const jitter = t < at + 0.35 ? (rnd(`j${frame}`) - 0.5) * 26 * (1 - prog(t, at, 0.35)) : 0;
  const flick = 0.9 + 0.1 * rnd(`f${frame}`);
  const zoom = lerp(1, 1.14, clamp01((t - s.t0) / Math.max(s.t1 - s.t0, 1)));
  const cxs = px + (sx + sw / 2) * w, cys = py + (sy + sh / 2) * h;
  const W2 = sw * w, H2 = sh * h;
  const glow = (off ? 1 - off : 1) * flick;
  return (
    <AbsoluteFill style={{ background: "#04070d", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${zoom})`, transformOrigin: `${cxs}px ${cys}px` }}>
        <Img src={staticFile(`photos/${p.photo}.jpg`)} style={{ position: "absolute", left: px, top: py, width: w, height: h, filter: "brightness(0.68) saturate(0.85) contrast(1.15)" }} />
        <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(40,70,130,0.75), rgba(14,24,48,0.8))", mixBlendMode: "multiply" }} />
        {/* the room lit by the set */}
        <div style={{ position: "absolute", left: cxs - W2 * 1.3, top: cys - H2 * 1.35, width: W2 * 2.6, height: H2 * 2.7, background: "radial-gradient(closest-side, rgba(130,185,255,0.6), rgba(90,140,230,0.25) 55%, transparent)", mixBlendMode: "screen", opacity: glow }} />
        <div style={{ position: "absolute", left: cxs - W2 / 2, top: cys - H2 / 2, width: W2, height: H2, overflow: "hidden", borderRadius: `${W2 * 0.09}px / ${H2 * 0.11}px`, background: "#0b1830" }}>
          {/* static, a new pattern each frame */}
          <svg width={W2} height={H2} style={{ position: "absolute", opacity: (1 - on * 0.93) * (1 - off) }}>
            <filter id="tvn"><feTurbulence type="fractalNoise" baseFrequency="0.55 0.8" numOctaves={2} seed={frame % 97} /><feColorMatrix values="0 0 0 0 0.75  0 0 0 0 0.85  0 0 0 0 1  1.9 1.9 0 0 -1.35" /></filter>
            <rect width={W2} height={H2} fill="#1d2c4a" /><rect width={W2} height={H2} filter="url(#tvn)" />
          </svg>
          <div style={{ position: "absolute", inset: 0, opacity: on * (1 - off), background: "radial-gradient(circle at 50% 42%, #2f62c4, #12295e 75%)", transform: `translateX(${jitter}px)` }}>
            <div style={{ position: "absolute", width: "100%", top: "9%", textAlign: "center", fontFamily: F.body, fontWeight: 800, fontSize: W2 * 0.05, letterSpacing: W2 * 0.006, color: "#DDE9FF" }}>{p.label ?? "TONIGHT'S NUMBER"}</div>
            <div style={{ position: "absolute", width: "100%", top: "21%", textAlign: "center", fontFamily: F.head, fontWeight: 900, fontSize: W2 * 0.4, lineHeight: 1.1, letterSpacing: -W2 * 0.008, color: "#FFE27A", textShadow: "0 0 40px rgba(255,220,110,0.55)" }}>{p.number}</div>
          </div>
          <AbsoluteFill style={{ background: "repeating-linear-gradient(0deg, rgba(0,0,0,0.22) 0 2px, transparent 2px 5px)" }} />
          <div style={{ position: "absolute", left: 0, width: "100%", height: H2 * 0.2, top: ((t * 0.35) % 1.3 - 0.2) * H2, background: "linear-gradient(180deg, transparent, rgba(255,255,255,0.09), transparent)" }} />
          <AbsoluteFill style={{ boxShadow: `inset 0 0 ${W2 * 0.12}px rgba(0,0,0,0.75)`, background: "linear-gradient(130deg, rgba(255,255,255,0.10), transparent 35%)" }} />
          {off > 0 && <AbsoluteFill style={{ background: "#05080f", opacity: off }} />}
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,7,13,0.5), transparent 22%, transparent 66%, rgba(4,7,13,0.85))" }} />
      {p.kicker && <div style={{ position: "absolute", left: l.x0, top: l.tall ? 230 : 120, width: l.w, textAlign: l.tall ? "center" : "right" }}><Rise at={s.t0 + 0.3} from="down" dist={20}><Kicker size={l.tall ? 36 : 32}>{p.kicker}</Kicker></Rise></div>}
    </AbsoluteFill>
  );
};

/* =====================================================================================
   CAPSPIN      props: photo (blurred behind), number, cue (the cap lands number side up), big, bigCue, sub
   One cap spins through the air in close-up and lands with its number showing.
   ===================================================================================== */
export const CapSpin: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const land = when(s, p.cue);
  const k = clamp01((t - s.t0) / Math.max(land - s.t0, 0.5));
  const turns = 7 * Math.PI * ease.out(k) ; // ends on an odd half turn: number side up
  const c = Math.cos(turns);
  const outside = c > 0; // starts with the plain side showing
  const squash = k >= 1 ? 1 : Math.max(0.05, Math.abs(c));
  const lift = Math.sin(Math.min(k, 1) * Math.PI) * -90;
  const R = l.tall ? 390 : 330;
  const cx = l.tall ? l.cx : 620, cy = (l.tall ? 640 : 480) + lift;
  const hit = pop(t, fps, land, { damping: 9 });
  const bigAt = when(s, p.bigCue ?? p.cue);
  return (
    <AbsoluteFill style={{ background: "#080d16", overflow: "hidden" }}>
      {p.photo && <Img src={staticFile(`photos/${p.photo}.jpg`)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", filter: "blur(9px) brightness(0.34) sepia(0.35) saturate(1.3)", transform: `scale(${1.12 + 0.06 * k})` }} />}
      <AbsoluteFill style={{ background: `radial-gradient(${R * 2.6}px ${R * 2.2}px at ${cx}px ${l.tall ? 640 : 480}px, rgba(255,205,110,0.30), transparent 70%), linear-gradient(180deg, transparent 60%, rgba(6,10,18,0.9))` }} />
      <div style={{ position: "absolute", left: cx - R, top: (l.tall ? 640 : 480) + R * 0.86, width: R * 2, height: R * 0.32, borderRadius: "50%", background: "rgba(0,0,0,0.6)", filter: "blur(26px)", opacity: 0.5 + 0.5 * k }} />
      <svg width={l.W} height={l.H} style={{ position: "absolute" }}>
        <CapDefs />
        <g transform={`translate(${cx} ${cy}) rotate(${lerp(-24, -7, ease.out(k))}) scale(${(R / 99) * (k >= 1 ? lerp(1.08, 1, clamp01(hit)) : 1)} ${(R / 99) * squash * (k >= 1 ? lerp(1.08, 1, clamp01(hit)) : 1)})`}>
          <Cap number={p.number} outside={outside && k < 1} />
        </g>
      </svg>
      {p.big && (
        <div style={l.tall ? { position: "absolute", left: l.x0, width: l.w, top: 1010, textAlign: "center" } : { position: "absolute", left: 1040, width: 760, top: 330 }}>
          <Rise at={bigAt}>
            <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 120 : 122, lineHeight: 0.98, letterSpacing: -3, color: C.white, textShadow: "0 8px 40px rgba(0,0,0,0.7)" }}>{p.big}</div>
            {p.sub && <Body tone="navy" size={38} style={{ marginTop: 22, color: C.cream }}>{p.sub}</Body>}
          </Rise>
        </div>
      )}
    </AbsoluteFill>
  );
};

/* =====================================================================================
   CAPFLOOD     props: number, cue (the flood starts; one cap before that), fullCue (screen full), big, bigCue, sub
   One winning cap becomes hundreds, until they bury the screen.
   ===================================================================================== */
export const CapFlood: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const N = 330;
  const start = when(s, p.cue), full = p.fullCue ? when(s, p.fullCue) : s.t0 + (s.t1 - s.t0) * 0.6;
  const bigAt = when(s, p.bigCue ?? p.fullCue ?? p.cue);
  const items = React.useMemo(() => {
    // a jittered grid, revealed from the middle outwards, so the screen really does fill
    const cols = l.tall ? 14 : 24, rows = Math.ceil(N / cols);
    return Array.from({ length: cols * rows }, (_, i) => {
      const x = ((i % cols) + 0.5 + (rnd(`x${i}`) - 0.5) * 0.9) / cols * l.W, y = (Math.floor(i / cols) + 0.5 + (rnd(`y${i}`) - 0.5) * 0.9) / rows * l.H;
      return { x, y, rot: (rnd(`r${i}`) - 0.5) * 70, r: lerp(58, 84, rnd(`s${i}`)), d: Math.hypot(x - l.cx, (y - l.cy) * 1.2) + rnd(`d${i}`) * 260 };
    }).sort((a, b) => a.d - b.d);
  }, [l.W, l.H, l.cx, l.cy, l.tall]);
  const veil = prog(t, bigAt - 0.1, 0.4);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, #24324a, #080d16 75%)", overflow: "hidden" }}>
      <svg width={l.W} height={l.H} style={{ position: "absolute", transform: `scale(${lerp(1.12, 1, prog(t, s.t0, s.t1 - s.t0, ease.lin))})` }}>
        <CapDefs />
        <symbol id="cap1" viewBox="-100 -100 200 200" overflow="visible"><Cap number={p.number} /></symbol>
        {items.map((c, i) => {
          // doubling: cap i appears at a time proportional to log2(i)
          const at = i === 0 ? s.t0 : start + (Math.log2(i + 1) / Math.log2(items.length)) * Math.max(full - start, 0.6);
          if (t < at) return null;
          const g = i === 0 ? 1 : Math.max(0, pop(t, fps, at, { damping: 13 }));
          const R = i === 0 ? lerp(190, 84, prog(t, start, 0.7, ease.inOut)) : c.r;
          const x = i === 0 ? l.cx : c.x, y = i === 0 ? l.cy : c.y;
          return (
            <g key={i} transform={`translate(${x} ${y}) rotate(${i === 0 ? -7 : c.rot}) scale(${g})`}>
              <circle cx={6} cy={12} r={R * 0.98} fill="rgba(0,0,0,0.42)" />
              <use href="#cap1" x={-R} y={-R} width={R * 2} height={R * 2} />
            </g>
          );
        })}
      </svg>
      {p.big && (
        <>
          <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 46%, rgba(8,13,22,0.93) 0%, rgba(8,13,22,0.72) 45%, rgba(8,13,22,0.25) 100%)", opacity: veil }} />
          <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.cy, transform: "translateY(-50%)", textAlign: "center" }}>
            <Rise at={bigAt} from="scale">
              <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 150 : 190, lineHeight: 0.98, letterSpacing: -5, color: C.white, textShadow: "0 10px 50px rgba(0,0,0,0.9)" }}>{p.big}</div>
              {p.sub && <Rise at={p.subCue ? when(s, p.subCue) : bigAt}><Body tone="navy" size={p.subCue ? 58 : 44} style={{ marginTop: 22, color: p.subCue ? C.yellow : C.cream }}>{p.sub}</Body></Rise>}
            </Rise>
          </div>
        </>
      )}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 72%, rgba(8,13,22,0.9))" }} />
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   CAPSHEET     props: winners (60), duds (510), pick (349), winCue, dudCue, zoomCue (camera goes to the pick, still a dud),
                       flipCue (it turns gold), labels {win, dud, blank, before, after},
                       intro + introText (shown until the winners light up), lit (already coloured in), overview (never zooms)
   All the numbers from 000 to 999 as a sheet of caps. The pick is always a dud until flipCue.
   ===================================================================================== */
export const CapSheet: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const pick: number = p.pick ?? 349, winners: number = p.winners ?? 60, duds: number = p.duds ?? 510;
  const kind = React.useMemo(() => {
    const order = Array.from({ length: 1000 }, (_, i) => i).filter((i) => i !== pick).sort((a, b) => rnd(`o${a}`) - rnd(`o${b}`));
    const out = new Array(1000).fill("blank");
    order.slice(0, winners).forEach((i) => (out[i] = "win"));
    order.slice(winners, winners + duds - 1).forEach((i) => (out[i] = "dud"));
    out[pick] = "dud";
    return out as string[];
  }, [pick, winners, duds]);
  const cols = l.tall ? 25 : 40, rows = 1000 / cols;
  const cell = l.tall ? 23.5 : 28.5;
  const gx = l.tall ? l.cx - (cols * cell) / 2 : l.x0, gy = l.tall ? l.y0 : l.y0 - 12;
  // lit: the winners and duds are already coloured in when the scene opens. overview: never zoom to the pick.
  const wAt = p.lit ? s.t0 - 9 : when(s, p.winCue, 0, 4), dAt = p.lit ? s.t0 - 9 : when(s, p.dudCue, 1, 4);
  const zAt = p.overview ? Infinity : when(s, p.zoomCue, 2, 4), fAt = p.overview ? Infinity : when(s, p.flipCue, 3, 4);
  const z = prog(t, zAt, 1.5, ease.inOut);
  const px = gx + ((pick % cols) + 0.5) * cell, py = gy + (Math.floor(pick / cols) + 0.5) * cell;
  const Z = lerp(1, l.tall ? 13 : 11, z);
  const tx = lerp(0, l.cx - px, z), ty = lerp(0, l.cy - 20 - py, z);
  const flip = prog(t, fAt, 0.55, ease.inOut);
  const L = { win: "winning numbers", dud: "duds", blank: "not used", before: "A dud", after: "Now a winner", ...(p.labels ?? {}) };
  const Row: React.FC<{ n: number; label: string; color: string; at: number }> = ({ n, label, color, at }) => (
    <Rise at={at} style={{ display: "flex", alignItems: "center", gap: 24 }}>
      <div style={{ width: 34, height: 34, borderRadius: 34, background: color, flex: "none" }} />
      <div><div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 64 : 92, lineHeight: 1, color: C.cream }}>{fmt(n)}</div><div style={{ fontFamily: F.body, fontWeight: 700, fontSize: l.tall ? 26 : 32, color: C.muted }}>{label}</div></div>
    </Rise>
  );
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <svg width={l.W} height={l.H} style={{ position: "absolute" }}>
        <CapDefs />
        <g transform={`translate(${tx} ${ty}) translate(${px} ${py}) scale(${Z}) translate(${-px} ${-py})`}>
          {kind.map((k, i) => {
            const x = gx + ((i % cols) + 0.5) * cell, y = gy + (Math.floor(i / cols) + 0.5) * cell;
            if (z > 0.6 && (Math.abs(x - px) > 130 || Math.abs(y - py) > 90)) return null;
            const inn = clamp01((t - s.t0 - 0.1 - (i / 1000) * 0.7) * 5);
            const wave = (i % cols) / cols * 0.5 + rnd(`w${i}`) * 0.25;
            const win = k === "win" ? prog(t, wAt + wave, 0.25) : 0, dud = k === "dud" ? prog(t, dAt + wave, 0.25) : 0;
            const isPick = i === pick;
            const r = cell * 0.42;
            if (isPick && z > 0.02) return null;
            const fill = win > 0 ? C.yellow : dud > 0 ? "#5E6E86" : t < dAt ? "#3A4E70" : "#22324C";
            return (
              <g key={i} opacity={inn * (k === "blank" && t > dAt ? 0.45 : 1) * (1 - 0.72 * z)}>
                <circle cx={x} cy={y} r={r * (win > 0 ? lerp(1.35, 1.08, win) : 1)} fill={fill} />
                {z > 0.15 && <text x={x} y={y + r * 0.28} textAnchor="middle" style={{ fontFamily: F.head, fontWeight: 800, fontSize: r * 0.78 }} fill={k === "win" ? C.navy : "#B9C5D8"}>{String(i).padStart(3, "0")}</text>}
              </g>
            );
          })}
          {z > 0.02 && (
            <g transform={`translate(${px} ${py}) scale(${(cell * 0.62) / 100})`}>
              <circle r={104} fill="rgba(0,0,0,0.35)" cx={5} cy={9} />
              <g transform={`scale(${Math.max(0.04, Math.abs(Math.cos(flip * Math.PI)))} 1)`}>
                {flip < 0.5 ? (
                  <g><circle r={92} fill="#5E6E86" /><circle r={74} fill="#74859E" /><text y={20} textAnchor="middle" style={{ fontFamily: F.head, fontWeight: 900, fontSize: 58 }} fill="#1A2940">{pick}</text></g>
                ) : <Cap number={String(pick)} />}
              </g>
            </g>
          )}
        </g>
      </svg>
      <div style={{ opacity: 1 - prog(t, zAt, 0.4), position: "absolute", ...(l.tall ? { left: l.x0, width: l.w, top: l.y1 - 20, display: "flex", justifyContent: "space-around" } : { left: gx + cols * cell + 90, top: l.y0 + 90, display: "flex", flexDirection: "column", gap: 44 }) }}>
        {p.intro && t < wAt - 0.1 && <div style={{ position: "absolute", top: 0, width: l.tall ? l.w : 420 }}><Rise at={s.t0 + 0.6}><div style={{ fontFamily: F.head, fontWeight: 900, fontSize: 74, lineHeight: 1.05, color: C.cream }}>{p.intro}</div><Body tone="navy" size={34} style={{ marginTop: 14 }}>{p.introText}</Body></Rise></div>}
        <Row n={winners} label={L.win} color={C.yellow} at={wAt} />
        <Row n={duds} label={L.dud} color="#5E6E86" at={dAt} />
        <Row n={1000 - winners - duds} label={L.blank} color="#22324C" at={dAt + 0.5} />
      </div>
      {z > 0.6 && (
        <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.cy + (l.tall ? 215 : 205), textAlign: "center", fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 74 : 84, color: flip > 0.5 ? C.yellow : C.cream, opacity: prog(t, zAt + 1.1, 0.4), textShadow: "0 4px 14px #0E1A2B, 0 0 40px #0E1A2B, 0 0 40px #0E1A2B" }}>
          {flip > 0.5 ? L.after : L.before}
        </div>
      )}
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   WORKDAYS     props: kicker, perDay (money a day, text), years (27), climbCue, climbDur, fallCue (drops to "to" days),
                       to (5), topLabel, bottomLabel, note
   A pedicab wheel turns while the years of work stack up, a block a year. On fallCue nearly all of it vanishes.
   ===================================================================================== */
export const WorkDays: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const years: number = p.years ?? 27, to: number = p.to ?? 5;
  const cAt = when(s, p.climbCue, 0, 2), cDur = p.climbDur ?? 2.6;
  const fAt = p.fallCue ? when(s, p.fallCue, 1, 2) : Infinity;
  const up = p.from === "full" ? 1 : prog(t, cAt, cDur, ease.inOut);
  const down = t >= fAt ? prog(t, fAt, 1.1, ease.inOut) : 0;
  const yrs = years * up * (1 - down);
  const fallen = down > 0.97;
  // the wheel turns with the count, and runs backwards on the fall
  const ang = (p.from === "full" ? 0 : up * 1500) - down * 2200 + (down > 0 ? 0 : t * 40);
  const R = l.tall ? 200 : 235, wx = l.tall ? l.cx : l.x0 + R + 40, wy = l.tall ? l.y0 + 90 + R : l.cy + 20;
  const bx = l.tall ? l.x0 + 25 : 760, bw = l.tall ? l.w - 50 : 1010;
  const cols = 9, gap = 12, cw = (bw - gap * (cols - 1)) / cols, ch = l.tall ? 78 : 96;
  const by = l.tall ? wy + R + 230 : l.y0 + 330;
  const g = pop(t, fps, s.t0 + 0.05, { damping: 16 });
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `radial-gradient(700px 600px at ${wx}px ${wy}px, rgba(245,184,61,0.13), transparent 70%)` }} />
      <svg width={l.W} height={l.H} style={{ position: "absolute", transform: `scale(${g})`, transformOrigin: `${wx}px ${wy}px` }}>
        <g transform={`translate(${wx} ${wy}) rotate(${ang})`}>
          <circle r={R} fill="none" stroke="#0A111C" strokeWidth={34} />
          <circle r={R} fill="none" stroke="#2A3A54" strokeWidth={26} strokeDasharray="10 7" />
          <circle r={R - 24} fill="none" stroke="#C9D3E2" strokeWidth={9} />
          {Array.from({ length: 28 }).map((_, i) => {
            const a = (i / 28) * Math.PI * 2, b = a + (i % 2 ? 0.55 : -0.55);
            return <line key={i} x1={24 * Math.cos(b)} y1={24 * Math.sin(b)} x2={(R - 26) * Math.cos(a)} y2={(R - 26) * Math.sin(a)} stroke="#8FA0B8" strokeWidth={2.6} />;
          })}
          <circle r={30} fill="#C9D3E2" /><circle r={14} fill="#33435C" />
          <circle r={9} cx={R - 24} fill={C.yellow} />
        </g>
        <line x1={l.tall ? l.x0 : 60} x2={l.tall ? l.x1 : 690} y1={wy + R + 20} y2={wy + R + 20} stroke="#33435C" strokeWidth={6} strokeLinecap="round" />
      </svg>
      {p.perDay && <div style={{ position: "absolute", left: wx - 320, width: 640, top: wy + R + 38, textAlign: "center" }}><Rise at={s.t0 + 0.3}><Body tone="navy" size={34} style={{ color: C.cream, fontWeight: 700 }}>{p.perDay}</Body></Rise></div>}
      <div style={{ position: "absolute", left: bx, width: bw, top: l.tall ? by - 175 : l.y0 + 10, textAlign: l.tall ? "center" : "left" }}>
        <Kicker color={down > 0.3 ? C.red : C.yellow} size={l.tall ? 34 : 34}>{down > 0.3 ? p.bottomLabel : p.topLabel}</Kicker>
        <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 116 : 190, lineHeight: 1.05, letterSpacing: -4, color: down > 0.3 ? C.red : C.cream, fontVariantNumeric: "tabular-nums", transform: fallen ? `scale(${lerp(1.18, 1, prog(t, fAt + 1.1, 0.3))})` : undefined, transformOrigin: l.tall ? "50% 50%" : "0 60%" }}>
          {fallen ? `${to} days` : yrs < 1 && down > 0 ? `${Math.max(to, Math.round(yrs * 365))} days` : `${Math.round(yrs)} years`}
        </div>
      </div>
      {Array.from({ length: years }).map((_, i) => {
        const f = clamp01(yrs - i);
        const last = i === 0 && down > 0.9;
        const x = bx + (i % cols) * (cw + gap), y = by + Math.floor(i / cols) * (ch + gap);
        return (
          <div key={i} style={{ position: "absolute", left: x, top: y, width: cw, height: ch, borderRadius: 12, background: "rgba(143,160,184,0.13)", overflow: "hidden" }}>
            <div style={{ position: "absolute", inset: 0, width: `${(last ? Math.max(f, to / 365) : f) * 100}%`, minWidth: last ? 3 : 0, background: down > 0.3 ? C.red : C.yellow }} />
            <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: F.head, fontWeight: 800, fontSize: 30, color: f > 0.6 ? C.navy : "rgba(143,160,184,0.55)" }}>{i + 1}</div>
          </div>
        );
      })}
      {p.note && <div style={{ position: "absolute", left: bx, width: bw, top: by + Math.ceil(years / cols) * (ch + gap) + 8, textAlign: l.tall ? "center" : "left" }}><Body tone="navy" size={28}>{p.note}</Body></div>}
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   CAPPARTS     props: kicker, caps[{number, prize, code, verdict, sub, color, cue}] (one or two; code "" leaves the line blank),
                       parts[{of: "number" | "prize" | "code", label, text, cue}] (one cap only: callouts beside it), note
   What is printed inside a cap. One big cap with callouts, or two caps side by side: same number, one with a security code.
   ===================================================================================== */
const BigCap: React.FC<{ number: string; prize?: string; code?: string; codeGlow?: number; dim?: number }> = ({ number, prize, code, codeGlow = 0, dim = 0 }) => (
  <g opacity={1 - dim}>
    <circle cx={5} cy={10} r={100} fill="rgba(0,0,0,0.4)" />
    <path d={RIM} fill="url(#capGold)" /><path d={RIM_IN} fill="url(#capGold2)" />
    <circle r={76} fill="#8D6420" /><circle r={73} fill="url(#capLiner)" />
    <text y={-2} textAnchor="middle" style={{ fontFamily: F.head, fontWeight: 900, fontSize: 60, letterSpacing: -1.5 }} fill="#B3231B">{number}</text>
    {prize && <text y={21} textAnchor="middle" style={{ fontFamily: F.body, fontWeight: 800, fontSize: 14.5 }} fill="#1A2940">{prize}</text>}
    {code !== undefined && (
      <g transform="translate(0 41)">
        <rect x={-41} y={-11.5} width={82} height={16.5} rx={3} fill={code ? `rgba(245,184,61,${0.25 + 0.6 * codeGlow})` : "none"} stroke={code ? "#8D6420" : "#B3231B"} strokeWidth={1.3} strokeDasharray={code ? undefined : "4 3"} />
        <text y={1.5} textAnchor="middle" style={{ fontFamily: "monospace", fontWeight: 700, fontSize: 11.5, letterSpacing: 0.8 }} fill={code ? "#1A2940" : "#B3231B"}>{code || "no code"}</text>
      </g>
    )}
  </g>
);
export const CapParts: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const caps: any[] = p.caps, two = caps.length > 1;
  const parts: any[] = p.parts ?? [];
  const R = two ? (l.tall ? 215 : 235) : l.tall ? 340 : 330;
  const pos = (i: number) => two ? (l.tall ? { x: l.x0 + R + 20, y: l.y0 + 260 + i * 470 } : { x: l.cx + (i ? 1 : -1) * 420, y: l.cy - 70 }) : l.tall ? { x: l.cx, y: l.y0 + 330 } : { x: 560, y: l.cy + 10 };
  const partY: Record<string, number> = { number: -22, prize: 16, code: 38 };
  return (
    <AbsoluteFill>
      {p.kicker && <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.y0 - 60, textAlign: "center" }}><Rise at={s.t0 + 0.2} from="down" dist={24}><Kicker>{p.kicker}</Kicker></Rise></div>}
      <svg width={l.W} height={l.H} style={{ position: "absolute" }}>
        <CapDefs />
        {caps.map((c, i) => {
          const g = pop(t, fps, s.t0 + 0.1 + i * 0.25, { damping: 13 });
          const { x, y } = pos(i);
          const glow = parts.find((q) => q.of === "code") ? prog(t, when(s, parts.find((q) => q.of === "code").cue), 0.4) : 1;
          return <g key={i} transform={`translate(${x} ${y}) rotate(${lerp(i ? 14 : -14, two ? (i ? 3 : -3) : -3, clamp01(g)) + Math.sin(t * 0.8 + i * 2) * 0.8}) scale(${(R / 100) * Math.max(0, g)})`}><BigCap number={c.number ?? "349"} prize={c.prize} code={c.code} codeGlow={glow} /></g>;
        })}
        {!two && !l.tall && parts.map((q, i) => {
          const k = prog(t, when(s, q.cue, i, parts.length), 0.45);
          const { x, y } = pos(0);
          const y1 = y + partY[q.of] * (R / 100), y2 = l.y0 + 110 + ((i + 0.5) * (l.h - 200)) / parts.length;
          const x1 = x + (q.of === "number" ? 0.6 : 0.46) * R, x2 = 1010;
          return <g key={i} opacity={k > 0 ? 1 : 0}><path d={`M${x1},${y1} L${lerp(x1, x1 + 190, k)},${lerp(y1, y1, k)} L${lerp(x1, x2, k)},${lerp(y1, y2, k)}`} fill="none" stroke={C.yellow} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" /><circle cx={x1} cy={y1} r={9} fill={C.yellow} /></g>;
        })}
      </svg>
      {two && caps.map((c, i) => {
        const { x, y } = pos(i);
        const at = when(s, c.cue, i, 2);
        return (
          <div key={i} style={l.tall ? { position: "absolute", left: x + R + 40, width: l.x1 - x - R - 40, top: y - 90 } : { position: "absolute", left: x - 380, width: 760, top: y + R + 26, textAlign: "center" }}>
            <Rise at={at} from="scale">
              <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 64 : 78, lineHeight: 1.02, letterSpacing: -2, color: c.color === "red" ? C.red : c.color === "cream" ? C.cream : C.yellow }}>{c.verdict}</div>
              {c.sub && <Body tone="navy" size={l.tall ? 32 : 36} style={{ marginTop: 10, color: C.cream }}>{c.sub}</Body>}
            </Rise>
          </div>
        );
      })}
      {!two && parts.map((q, i) => (
        <div key={i} style={l.tall ? { position: "absolute", left: l.x0, width: l.w, top: l.y0 + 690 + i * 130, textAlign: "center" } : { position: "absolute", left: 1040, width: 760, top: l.y0 + 110 + ((i + 0.5) * (l.h - 200)) / parts.length, transform: "translateY(-50%)" }}>
          <Rise at={when(s, q.cue, i, parts.length) + 0.2}>
            <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 54 : 66, lineHeight: 1.05, letterSpacing: -1.5, color: C.white }}>{q.label}</div>
            {q.text && <Body tone="navy" size={l.tall ? 32 : 38} style={{ marginTop: 8, color: C.cream }}>{q.text}</Body>}
          </Rise>
        </div>
      ))}
      {p.note && <div style={{ position: "absolute", right: l.W - l.x1, top: 56, opacity: prog(t, s.t0 + 0.8, 0.5) }}><Body tone="navy" size={24}>{p.note}</Body></div>}
    </AbsoluteFill>
  );
};

/* =====================================================================================
   BILLSCALE    props: kicker, bill {value, big, text, cue}, whole {value, big, text, cue}, dot {value, big, text, cue}, source
   Three amounts drawn to scale by area: the bill, the whole economy it is a part of, and a budget so small it is a speck.
   ===================================================================================== */
export const BillScale: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const bAt = when(s, p.bill.cue, 0, 3), wAt = when(s, p.whole.cue, 1, 3), dAt = when(s, p.dot.cue, 2, 3);
  const RW = l.tall ? 330 : 335;
  const RB = RW * Math.sqrt(p.bill.value / p.whole.value), RD = Math.max(1.6, RW * Math.sqrt(p.dot.value / p.whole.value));
  const zoomOut = prog(t, wAt - 0.1, 1.0, ease.inOut);
  const S = lerp(1.32, 1, zoomOut);
  const cx = l.tall ? l.cx : 560, cy = l.tall ? l.y0 + 370 : l.cy + 5;
  const g = pop(t, fps, bAt - 0.15, { damping: 15 });
  const by = cy + (RW - RB) * zoomOut - 6 * zoomOut;
  const dx = cx + RW * 0.8, dy = cy - RW * 0.93;
  const lab = (o: any, at: number, color: string, i: number) => (
    <Rise key={i} at={at} from="left" style={{ display: "flex", gap: 24, alignItems: "flex-start" }}>
      <div style={{ width: 26, height: 26, borderRadius: 26, background: color, marginTop: l.tall ? 16 : 24, flex: "none" }} />
      <div><div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 62 : 82, lineHeight: 1.05, letterSpacing: -2, color: C.white }}>{o.big}</div><Body tone="navy" size={l.tall ? 29 : 34} style={{ color: C.cream }}>{o.text}</Body></div>
    </Rise>
  );
  return (
    <AbsoluteFill>
      <svg width={l.W} height={l.H} style={{ position: "absolute" }}>
        <defs>
          <radialGradient id="bsBill" cx="0.38" cy="0.3" r="0.85"><stop offset="0" stopColor="#FFE9A8" /><stop offset="0.55" stopColor={C.yellow} /><stop offset="1" stopColor="#B87C1C" /></radialGradient>
          <radialGradient id="bsWhole" cx="0.4" cy="0.3" r="0.9"><stop offset="0" stopColor="#3D5478" /><stop offset="1" stopColor="#1F2F4A" /></radialGradient>
        </defs>
        <g opacity={zoomOut}><circle cx={cx} cy={cy} r={RW * lerp(0.8, 1, zoomOut)} fill="url(#bsWhole)" stroke="#6C85AE" strokeWidth={3} /></g>
        <circle cx={cx} cy={by} r={RB * S * Math.max(0, g)} fill="url(#bsBill)" />
        {t > bAt && <text x={cx} y={by + 26} textAnchor="middle" opacity={prog(t, bAt + 0.1, 0.3)} style={{ fontFamily: F.head, fontWeight: 900, fontSize: 86 * S, letterSpacing: -3 }} fill={C.navy}>{p.bill.big.split(" ")[0]}</text>}
        {t > dAt && (
          <g>
            <circle cx={dx} cy={dy} r={RD} fill={C.red} />
            <circle cx={dx} cy={dy} r={lerp(120, 30, prog(t, dAt, 0.7, ease.out))} fill="none" stroke={C.red} strokeWidth={5} opacity={prog(t, dAt, 0.2)} />
          </g>
        )}
      </svg>
      {p.kicker && <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.y0 - 60, textAlign: "center" }}><Rise at={s.t0 + 0.2} from="down" dist={24}><Kicker>{p.kicker}</Kicker></Rise></div>}
      <div style={l.tall ? { position: "absolute", left: l.x0 + 60, width: l.w - 60, top: l.y0 + 730, display: "flex", flexDirection: "column", gap: 14 } : { position: "absolute", left: 1010, width: 790, top: l.y0 + 70, display: "flex", flexDirection: "column", gap: 40 }}>
        {lab(p.bill, bAt, C.yellow, 0)}{lab(p.whole, wAt + 0.3, "#6C85AE", 1)}{lab(p.dot, dAt, C.red, 2)}
      </div>
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   NOTPROVEN    props: kicker, cards[{who, text, cue}], stampCue (stamps land one after another), stamp ("NOT PROVEN"), foot, footCue
   Who was accused: name cards pinned in a row, then the same stamp lands on every one of them.
   ===================================================================================== */
export const NotProven: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const cards: any[] = p.cards, n = cards.length;
  const sAt = p.noStamp ? 1e6 : when(s, p.stampCue, 2, 3);
  const cw = l.tall ? l.w - 40 : (l.w - 60 * (n - 1)) / n, ch = l.tall ? 250 : p.noStamp ? 410 : 430;
  return (
    <AbsoluteFill>
      {p.kicker && <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.y0 - 50, textAlign: "center" }}><Rise at={s.t0 + 0.15} from="down" dist={24}><Kicker>{p.kicker}</Kicker></Rise></div>}
      {cards.map((c, i) => {
        const at = c.cue ? when(s, c.cue) : s.t0 + 0.2 + i * 0.35;
        const g = pop(t, fps, at, { damping: 14 });
        const k = sAt + i * 0.38;
        const st = Math.min(1, pop(t, fps, k, { damping: 12, stiffness: 260 }));
        const x = l.tall ? l.x0 + 20 : l.x0 + i * (cw + 60), y = l.tall ? l.y0 + 50 + i * (ch + 40) : l.y0 + 90;
        const rot = [-2, 1.4, -1][i % 3];
        return (
          <div key={i} style={{ position: "absolute", left: x, top: y, width: cw, height: ch, transform: `rotate(${rot}deg) scale(${Math.max(0, g)})`, opacity: t < at ? 0 : 1 }}>
            <div style={{ position: "absolute", inset: 0, background: "linear-gradient(160deg, #F6EFDF, #DCCFB2)", borderRadius: 10, boxShadow: "0 26px 60px rgba(0,0,0,0.5)", padding: l.tall ? "44px 40px" : "70px 40px 40px", boxSizing: "border-box", textAlign: "center" }}>
              <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 52 : p.noStamp ? 68 : 56, lineHeight: 1.08, letterSpacing: -1.5, color: C.navy }}>{c.who}</div>
              {c.text && <div style={{ fontFamily: F.body, fontWeight: 600, fontSize: l.tall ? 30 : p.noStamp ? 44 : 33, lineHeight: 1.3, color: "#46536A", marginTop: 16 }}>{c.text}</div>}
            </div>
            <div style={{ position: "absolute", left: "50%", top: -14, width: 34, height: 34, marginLeft: -17, borderRadius: 34, background: "radial-gradient(circle at 35% 30%, #FF9A8C, #B3231B)", boxShadow: "0 8px 12px rgba(0,0,0,0.4)" }} />
            {t >= k && <div style={{ position: "absolute", left: 0, right: 0, bottom: l.tall ? 14 : 44, display: "flex", justifyContent: "center" }}><div style={{ transform: `rotate(-7deg) scale(${lerp(2, 1, st)})`, opacity: clamp01((t - k) * 9), border: "6px solid #B3231B", borderRadius: 10, padding: "8px 24px", fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 48 : 54, letterSpacing: 2, color: "#B3231B", background: "rgba(246,239,223,0.75)", whiteSpace: "nowrap" }}>{p.stamp ?? "NOT PROVEN"}</div></div>}
          </div>
        );
      })}
      {p.foot && <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.tall ? l.y1 - 60 : l.y0 + 575, textAlign: "center" }}><Rise at={when(s, p.footCue)}><div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 52 : 68, letterSpacing: -2, color: C.yellow }}>{p.foot}</div></Rise></div>}
    </AbsoluteFill>
  );
};
