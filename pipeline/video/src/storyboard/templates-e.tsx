import React from "react";
import { AbsoluteFill } from "remotion";
import { lerp, pop, rnd, useT } from "../lib/anim";
import { Icon } from "../components/ui";
import { Body, C, F, Kicker, Rise, Source, Template, clamp01, colour, ease, fmt, ink, prog, sub, useL, when } from "./kit";

/* Templates made for the America video (December 2026): debtclock, ratings, glitch, debtline, peg, daycounter, groupgrid. */

const panel = (tone: "navy" | "cream") => (tone === "navy" ? C.navy2 : "#FFFFFF");
const line = (tone: "navy" | "cream") => (tone === "navy" ? "rgba(244,239,230,0.14)" : "rgba(14,26,43,0.12)");

const KickerRow: React.FC<{ s: any; text?: string; sub?: string }> = ({ s, text, sub: subText }) => {
  const l = useL();
  if (!text) return null;
  return (
    <div style={{ position: "absolute", left: l.x0, top: l.y0 - 30, width: l.w, textAlign: "center" }}>
      <Rise at={s.t0 + 0.2} from="down" dist={24}><Kicker>{text}</Kicker></Rise>
      {subText && (
        <Rise at={s.t0 + 0.45} from="down" dist={18} style={{ marginTop: 14 }}>
          <Body tone={s.tone} size={l.tall ? 36 : 34} style={{ color: sub(s.tone), fontWeight: 600 }}>{subText}</Body>
        </Rise>
      )}
    </div>
  );
};

/* =====================================================================================
   DEBTCLOCK    props: kicker, value (dollars, the figure the digits settle on), date (a line under the digits),
                       cue (when the digits start racing), dur, big (big words that land after, e.g. "$40 trillion"),
                       bigCue, source
   A debt-clock style counter: every digit rolls, the low ones fastest, and settles on the real figure.
   ===================================================================================== */
export const DebtClock: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const value: number = p.value;
  const at = when(s, p.cue, 0, 1, 0.3);
  const dur = p.dur ?? 2.6;
  const k = prog(t, at, dur, ease.out);
  const shown = Math.floor(value * k);
  const digits = fmt(shown).padStart(fmt(value).length, " ");
  const settled = k >= 1;
  const bigAt = p.bigCue ? when(s, p.bigCue) : at + dur + 0.3;
  const size = l.tall ? 78 : 118;
  const boxIn = pop(t, fps, s.t0 + 0.1, { damping: 18 });
  return (
    <AbsoluteFill>
      <KickerRow s={s} text={p.kicker} />
      <div style={{ position: "absolute", left: 0, width: l.W, top: l.cy - (l.tall ? 170 : 150), display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ transform: `scale(${boxIn})`, background: "#05090F", border: `4px solid ${C.navy3}`, borderRadius: 26, padding: l.tall ? "26px 26px" : "30px 48px", boxShadow: "0 24px 60px rgba(0,0,0,0.45)", display: "flex", alignItems: "center" }}>
          <span style={{ fontFamily: F.head, fontWeight: 900, fontSize: size, color: C.red, marginRight: 14 }}>$</span>
          {digits.split("").map((ch, i) => {
            const isDigit = /\d/.test(ch);
            // the low digits keep spinning a moment longer, like a real debt clock
            const fromEnd = digits.length - i;
            const blur = !settled && isDigit && fromEnd < 9 ? Math.min(3, (1 - k) * 12) : 0;
            return (
              <span key={i} style={{ fontFamily: F.head, fontWeight: 900, fontSize: size, color: ch === "," ? C.mutedDark : C.red, width: ch === "," ? size * 0.3 : size * 0.64, textAlign: "center", fontVariantNumeric: "tabular-nums", filter: blur ? `blur(${blur}px)` : undefined, textShadow: `0 0 24px rgba(227,70,59,${settled ? 0.55 : 0.3})` }}>
                {ch === " " ? "0" : ch}
              </span>
            );
          })}
        </div>
        {p.date && <Rise at={at + 0.4} style={{ marginTop: 26 }}><Body tone={s.tone} size={l.tall ? 32 : 34} style={{ color: sub(s.tone), fontWeight: 700 }}>{p.date}</Body></Rise>}
        {p.big && (
          <Rise at={bigAt} from="scale" style={{ marginTop: l.tall ? 50 : 40 }}>
            <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 120 : 150, letterSpacing: -3, color: ink(s.tone) }}>{p.big}</div>
          </Rise>
        )}
      </div>
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   RATINGS      props: kicker, sub (what a rating agency is, one line), agencies[{name, from, to, year, cue}],
                       dial {label, cue, label2, cue2} (optional: a credit-score dial first, then the cards),
                       cardsCue (when the cards come in, if there is a dial), stampDelay (seconds after each cue), gap (seconds between stamps when
                       the agencies have no cues of their own), source
   The three agencies as our own name cards (no logos). Each card's top grade is stamped down.
   ===================================================================================== */
const Dial: React.FC<{ at: number; label: string; label2?: string; at2?: number; tone: "navy" | "cream"; size: number }> = ({ at, label, label2, at2, tone, size }) => {
  const { t } = useT();
  const sweep = prog(t, at, 1.6, ease.inOut);
  const ang = lerp(-90, 62, sweep); // needle: low to "excellent"
  const r = size / 2;
  const seg = (a0: number, a1: number, col: string) => {
    const p0 = [r + r * 0.82 * Math.cos(((a0 - 180) * Math.PI) / 180), r + r * 0.82 * Math.sin(((a0 - 180) * Math.PI) / 180)];
    const p1 = [r + r * 0.82 * Math.cos(((a1 - 180) * Math.PI) / 180), r + r * 0.82 * Math.sin(((a1 - 180) * Math.PI) / 180)];
    return <path d={`M${p0[0]},${p0[1]} A${r * 0.82},${r * 0.82} 0 0 1 ${p1[0]},${p1[1]}`} stroke={col} strokeWidth={size * 0.09} fill="none" />;
  };
  const swap = at2 !== undefined ? prog(t, at2, 0.5) : 0;
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
      <svg width={size} height={size * 0.58} style={{ overflow: "visible" }}>
        {seg(2, 58, C.red)}
        {seg(62, 118, C.yellow)}
        {seg(122, 178, C.green)}
        <g transform={`translate(${r},${r}) rotate(${ang})`}>
          <line x1={0} y1={0} x2={0} y2={-r * 0.7} stroke={ink(tone)} strokeWidth={10} strokeLinecap="round" />
        </g>
        <circle cx={r} cy={r} r={18} fill={ink(tone)} />
      </svg>
      <div style={{ position: "relative", height: 70, width: size * 1.6, marginTop: 18 }}>
        <div style={{ position: "absolute", width: "100%", textAlign: "center", opacity: 1 - swap, fontFamily: F.head, fontWeight: 800, fontSize: 52, color: ink(tone) }}>{label}</div>
        {label2 && <div style={{ position: "absolute", width: "100%", textAlign: "center", opacity: swap, transform: `translateY(${(1 - swap) * 20}px)`, fontFamily: F.head, fontWeight: 800, fontSize: 52, color: C.yellow }}>{label2}</div>}
      </div>
    </div>
  );
};

export const Ratings: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const ags: any[] = p.agencies;
  const dial = p.dial;
  const cardsAt = dial ? when(s, p.cardsCue) : s.t0 + 0.3;
  const dialOut = dial ? prog(t, cardsAt - 0.5, 0.5) : 1;
  const base = p.cue ? when(s, p.cue) : cardsAt + 0.8;
  const cw = l.tall ? 300 : 430, ch = l.tall ? 520 : 520, gap = l.tall ? 24 : 60;
  return (
    <AbsoluteFill>
      <KickerRow s={s} text={p.kicker} sub={p.sub} />
      {dial && dialOut < 1 && (
        <div style={{ position: "absolute", left: 0, width: l.W, top: l.cy - 170, display: "flex", justifyContent: "center", opacity: 1 - dialOut }}>
          <Dial at={when(s, dial.cue)} label={dial.label} label2={dial.label2} at2={dial.cue2 ? when(s, dial.cue2) : undefined} tone={s.tone} size={l.tall ? 520 : 460} />
        </div>
      )}
      <div style={{ position: "absolute", left: 0, width: l.W, top: l.cy - ch / 2 + (p.sub ? 50 : 20), display: "flex", justifyContent: "center", gap, opacity: dialOut }}>
        {ags.map((a, i) => {
          const inAt = cardsAt + i * 0.18;
          const g = pop(t, fps, inAt, { damping: 16 });
          const st = (a.cue ? when(s, a.cue) : base + i * (p.gap ?? 0.45)) + (p.stampDelay ?? 0);
          const k = pop(t, fps, st, { damping: 11, stiffness: 220 });
          const stamped = t >= st;
          return (
            <div key={i} style={{ width: cw, height: ch, transform: `scale(${g})`, background: panel(s.tone), border: `3px solid ${line(s.tone)}`, borderRadius: 26, display: "flex", flexDirection: "column", alignItems: "center", paddingTop: 34, position: "relative", boxShadow: s.tone === "navy" ? "0 18px 50px rgba(0,0,0,0.35)" : "0 18px 40px rgba(14,26,43,0.12)" }}>
              <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 40 : 46, color: ink(s.tone), letterSpacing: -0.5 }}>{a.name}</div>
              <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: 24, letterSpacing: 4, color: sub(s.tone), marginTop: 8, textTransform: "uppercase" }}>America's grade</div>
              <div style={{ position: "relative", marginTop: 22, lineHeight: 1, fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 96 : 108, color: stamped ? sub(s.tone) : C.green, opacity: stamped ? 0.55 : 1 }}>
                {a.from}
                {stamped && <div style={{ position: "absolute", left: -10, right: -10, top: "52%", height: 10, background: C.red, transform: `scaleX(${clamp01((t - st) * 5)}) rotate(-8deg)`, borderRadius: 5 }} />}
              </div>
              {stamped && (
                <div style={{ position: "absolute", bottom: 26, display: "flex", flexDirection: "column", alignItems: "center", transform: `scale(${lerp(2.2, 1, k)}) rotate(-6deg)`, opacity: clamp01((t - st) * 8) }}>
                  <div style={{ border: `7px solid ${C.red}`, borderRadius: 14, padding: "4px 26px", fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 64 : 76, color: C.red }}>{a.to}</div>
                  <div style={{ marginTop: 10, fontFamily: F.head, fontWeight: 900, fontSize: 40, color: C.red }}>{a.year}</div>
                </div>
              )}
            </div>
          );
        })}
      </div>
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   GLITCH       props: text (default "$"), cue (the glitch), dur, caption, kicker
   A big dollar sign that tears and flickers like a video-game glitch for a moment, then holds.
   ===================================================================================== */
export const Glitch: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const at = when(s, p.cue);
  const dur = p.dur ?? 0.9;
  const on = t >= at && t < at + dur;
  const f = Math.floor(t * fps);
  const r = (n: number) => rnd(`${s.id}-${f}-${n}`);
  const size = l.tall ? 640 : 620;
  const shift = on ? (r(1) - 0.5) * 60 : 0;
  const inn = pop(t, fps, s.t0 + 0.1, { damping: 14 });
  const slices = on ? 7 : 1;
  const text = p.text ?? "$";
  const glyph = (dx: number, col: string, op: number, clip?: string) => (
    <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", transform: `translateX(${dx}px)`, clipPath: clip, opacity: op, mixBlendMode: s.tone === "navy" ? "screen" : "multiply" }}>
      <span style={{ fontFamily: F.head, fontWeight: 900, fontSize: size, lineHeight: 1, color: col }}>{text}</span>
    </div>
  );
  return (
    <AbsoluteFill>
      {p.kicker && <KickerRow s={s} text={p.kicker} />}
      <div style={{ position: "absolute", left: l.cx - 500, top: l.cy - 420, width: 1000, height: 760, transform: `scale(${inn})` }}>
        {on && glyph(-18 - shift * 0.4, "#00E5FF", 0.85)}
        {on && glyph(18 + shift * 0.4, "#FF2D55", 0.85)}
        {Array.from({ length: slices }).map((_, i) => {
          const y0 = (i / slices) * 100, y1 = ((i + 1) / slices) * 100;
          const dx = on ? (r(10 + i) - 0.5) * 140 * (r(30 + i) > 0.5 ? 1 : 0.2) : 0;
          return <React.Fragment key={i}>{glyph(dx, C.green, on && r(50) < 0.12 ? 0.2 : 1, `inset(${y0}% 0 ${100 - y1}% 0)`)}</React.Fragment>;
        })}
        {on && r(70) > 0.55 && <div style={{ position: "absolute", left: 0, right: 0, top: `${r(71) * 90}%`, height: 14 + r(72) * 30, background: s.tone === "navy" ? "rgba(244,239,230,0.75)" : "rgba(14,26,43,0.7)", transform: `translateX(${(r(73) - 0.5) * 200}px)` }} />}
      </div>
      {p.caption && (
        <div style={{ position: "absolute", left: 0, width: l.W, top: l.y1 - 90, textAlign: "center" }}>
          <Rise at={at + 0.2}><Body tone={s.tone} size={l.tall ? 46 : 50} style={{ color: ink(s.tone), fontWeight: 800 }}>{p.caption}</Body></Rise>
        </div>
      )}
    </AbsoluteFill>
  );
};

/* =====================================================================================
   DEBTLINE     props: kicker, points[[year, $ millions]] (the early years, drawn to scale), yMax ($ millions),
                       pin {x, label, cue}, rocketCue (the line carries on and shoots off the top),
                       topLabel, topCue (the label at the top edge: where the line ends up today), scaleNote, source
   The debt on one line: up and down for 45 years, down to zero in 1835, then off the top of the screen.
   ===================================================================================== */
export const DebtLine: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const pts: [number, number][] = p.points;
  const pin = p.pin;
  const rocketAt = when(s, p.rocketCue);
  const pinAt = when(s, pin?.cue);
  const x0 = pts[0][0], xEnd = p.xEnd ?? 1870;
  const W = l.w, H = l.h - (l.tall ? 230 : 120); // tall: room under the axis for the years and the source, above the captions
  const left = l.x0, top = l.y0 + 110;
  const yMax = p.yMax ?? Math.max(...pts.filter((q) => q[0] <= 1860).map((q) => q[1])) * 1.25;
  const X = (x: number) => left + ((x - x0) / (xEnd - x0)) * W;
  const Y = (y: number) => top + H - (y / yMax) * H;
  // phase 1: draw up to the pin; phase 2 (rocket): carry on to the end of the data, off the top
  const pinX = pin?.x ?? 1835;
  const d1 = prog(t, s.t0 + 0.4, Math.max(1.2, pinAt - s.t0 - 0.2), ease.inOut);
  const d2 = prog(t, rocketAt, 1.6, ease.in);
  const xNow = d2 > 0 ? lerp(pinX, xEnd, d2) : lerp(x0, pinX, d1);
  const vis = pts.filter((q) => q[0] <= xNow);
  const yAt = (x: number) => {
    for (let i = 1; i < pts.length; i++) if (x <= pts[i][0]) return lerp(pts[i - 1][1], pts[i][1], (x - pts[i - 1][0]) / (pts[i][0] - pts[i - 1][0]));
    return pts[pts.length - 1][1];
  };
  const path = [...vis, [xNow, yAt(xNow)] as [number, number]].map((q, i) => `${i ? "L" : "M"}${X(q[0]).toFixed(1)},${Math.max(Y(q[1]), -400).toFixed(1)}`).join(" ");
  const axis = line(s.tone);
  const topAt = when(s, p.topCue);
  // the label sits just left of where the line leaves the top of the chart, so the line doesn't run through it
  const xExit = (pts.find((q) => q[1] > yMax) ?? [xEnd])[0];
  const ticks: number[] = p.xTicks ?? [1790, 1810, 1835, 1860];
  const shake = d2 > 0.6 && d2 < 1 ? (rnd(`${s.id}${Math.floor(t * fps)}`) - 0.5) * 6 : 0;
  return (
    <AbsoluteFill style={{ transform: `translateX(${shake}px)` }}>
      <KickerRow s={s} text={p.kicker} />
      <svg width={l.W} height={l.H} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <line x1={left} x2={left + W} y1={Y(0)} y2={Y(0)} stroke={axis} strokeWidth={3} />
        {ticks.map((v) => (
          <text key={v} x={X(v)} y={Y(0) + 50} textAnchor="middle" fontFamily={F.body} fontWeight={700} fontSize={30} fill={sub(s.tone)} opacity={prog(t, s.t0 + 0.4, 0.5)}>{v}</text>
        ))}
        <path d={path} fill="none" stroke={C.red} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
        {pin && t >= pinAt && (
          <g opacity={clamp01((t - pinAt) * 5)}>
            <line x1={X(pinX)} x2={X(pinX)} y1={Y(0)} y2={Y(0) - 140} stroke={ink(s.tone)} strokeWidth={3} opacity={0.6} />
            <circle cx={X(pinX)} cy={Y(0)} r={16 * pop(t, fps, pinAt)} fill={C.yellow} stroke={s.tone === "navy" ? C.navy : C.cream} strokeWidth={5} />
            <text x={X(pinX)} y={Y(0) - 158} textAnchor="middle" fontFamily={F.head} fontWeight={900} fontSize={44} fill={C.yellow}>{pin.label}</text>
            {pin.sub && <text x={X(pinX)} y={Y(0) - 208} textAnchor="middle" fontFamily={F.body} fontWeight={700} fontSize={30} fill={ink(s.tone)}>{pin.sub}</text>}
          </g>
        )}
      </svg>
      {p.topLabel && t >= topAt && (
        <div style={{ position: "absolute", left: X(xExit) - 544, width: 520, top: l.y0 + 30, textAlign: "right", opacity: clamp01((t - topAt) * 4) }}>
          <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: 64, color: C.red, transform: `translateY(${(1 - pop(t, fps, topAt)) * 30}px)` }}>↑ {p.topLabel}</div>
          {p.topSub && <Body tone={s.tone} size={30} style={{ color: sub(s.tone), fontWeight: 700 }}>{p.topSub}</Body>}
        </div>
      )}
      {p.scaleNote && !l.tall && <div style={{ position: "absolute", left: l.x0, top: l.y0 + 30, maxWidth: 760, fontFamily: F.body, fontWeight: 600, fontSize: 24, color: sub(s.tone), opacity: 0.85 }}>{p.scaleNote}</div>}
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   PEG          props: kicker, currencies[] (symbols), pinCue (currencies tie to the dollar), goldCue (the dollar ties
                       to gold), goldLabel, centreCue (the dollar glows: the centre of the world's money), centreText,
                       snap (true: everything starts tied, and at snapCue the dollar-gold line breaks), snapCue, snapText
   ===================================================================================== */
export const Peg: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const cur: string[] = p.currencies ?? ["£", "₣", "¥", "kr"];
  const snap = !!p.snap;
  const pinAt = snap ? s.t0 - 5 : when(s, p.pinCue);
  const goldAt = snap ? s.t0 - 5 : when(s, p.goldCue);
  const snapAt = snap ? when(s, p.snapCue) : Infinity;
  const centreAt = p.centreCue ? when(s, p.centreCue) : Infinity;
  const tall = l.tall;
  const cx = tall ? l.cx : l.cx - 40, cy = tall ? l.cy + 40 : l.cy + 40;
  const curX = tall ? l.cx - 330 : l.x0 + 170, goldX = tall ? l.cx + 300 : l.x1 - 220;
  const R = tall ? 62 : 74, RD = tall ? 110 : 130;
  const ys = cur.map((_, i) => cy + (i - (cur.length - 1) / 2) * (tall ? 170 : 190));
  const cIn = pop(t, fps, s.t0 + 0.2, { damping: 16 });
  const glow = t >= centreAt ? 0.5 + 0.5 * Math.sin((t - centreAt) * 5) : 0;
  const snapK = prog(t, snapAt, 0.9, ease.out);
  const ink2 = ink(s.tone);
  return (
    <AbsoluteFill>
      <KickerRow s={s} text={p.kicker} />
      <svg width={l.W} height={l.H} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        {cur.map((c, i) => {
          const k = prog(t, pinAt + i * 0.15, 0.6, ease.inOut);
          const x1 = curX + R, y1 = ys[i], x2 = cx - RD, y2 = cy;
          return <line key={i} x1={x1} y1={y1} x2={lerp(x1, x2, k)} y2={lerp(y1, y2, k)} stroke={C.green} strokeWidth={7} strokeLinecap="round" strokeDasharray="2 16" opacity={0.95} />;
        })}
        {(() => {
          const k = prog(t, goldAt, 0.8, ease.inOut);
          const xa = cx + RD, xb = goldX - 150;
          if (!snap) return <line x1={xa} y1={cy} x2={lerp(xa, xb, k)} y2={cy} stroke={C.yellow} strokeWidth={12} strokeLinecap="round" />;
          const mid = (xa + xb) / 2;
          return (
            <g>
              <line x1={xa} y1={cy} x2={mid - 10} y2={cy + snapK * 120} stroke={t >= snapAt ? C.red : C.yellow} strokeWidth={12} strokeLinecap="round" opacity={1 - snapK * 0.4} />
              <line x1={mid + 10} y1={cy + snapK * 120} x2={xb} y2={cy} stroke={t >= snapAt ? C.red : C.yellow} strokeWidth={12} strokeLinecap="round" opacity={1 - snapK * 0.4} />
            </g>
          );
        })()}
      </svg>
      {cur.map((c, i) => {
        const g = pop(t, fps, (snap ? s.t0 : pinAt - 0.6) + i * 0.12, { damping: 15 });
        return (
          <div key={i} style={{ position: "absolute", left: curX - R, top: ys[i] - R, width: R * 2, height: R * 2, borderRadius: "50%", background: panel(s.tone), border: `4px solid ${line(s.tone)}`, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${g})`, fontFamily: F.head, fontWeight: 900, fontSize: R * 0.9, color: ink2 }}>{c}</div>
        );
      })}
      {!tall && <div style={{ position: "absolute", left: curX - 150, width: 300, top: ys[ys.length - 1] + R + 18, textAlign: "center", opacity: prog(t, pinAt, 0.5), fontFamily: F.body, fontWeight: 800, fontSize: 26, letterSpacing: 3, color: sub(s.tone), textTransform: "uppercase" }}>Other currencies</div>}
      <div style={{ position: "absolute", left: cx - RD, top: cy - RD, width: RD * 2, height: RD * 2, borderRadius: "50%", background: C.green, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${cIn * (1 + glow * 0.06)})`, boxShadow: `0 0 ${30 + glow * 60}px rgba(47,191,113,${0.35 + glow * 0.4})`, fontFamily: F.head, fontWeight: 900, fontSize: RD * 1.2, color: C.navy }}>$</div>
      {(() => {
        const g = pop(t, fps, snap ? s.t0 : goldAt + 0.5, { damping: 14 });
        const fall = snap ? snapK : 0;
        return (
          <div style={{ position: "absolute", left: goldX - 150, top: cy - 70, width: 300, display: "flex", flexDirection: "column", alignItems: "center", transform: `scale(${g}) translateY(${fall * 40}px)`, opacity: 1 - fall * 0.55 }}>
            <svg width={260} height={140} viewBox="0 0 260 140">
              <polygon points="40,20 220,20 255,125 5,125" fill={C.yellow} stroke={C.amber} strokeWidth={6} />
              <polygon points="62,34 198,34 222,108 38,108" fill="none" stroke="rgba(255,255,255,0.45)" strokeWidth={4} />
              <text x={130} y={88} textAnchor="middle" fontFamily={F.head} fontWeight={900} fontSize={34} fill={C.amber}>GOLD</text>
            </svg>
            <div style={{ marginTop: 18, fontFamily: F.head, fontWeight: 900, fontSize: tall ? 40 : 46, color: C.yellow, whiteSpace: "nowrap" }}>{p.goldLabel ?? "$35 an ounce"}</div>
          </div>
        );
      })()}
      {p.centreText && t >= centreAt && (
        <div style={{ position: "absolute", left: 0, width: l.W, top: l.y1 - 40, textAlign: "center" }}>
          <Rise at={centreAt}><Body tone={s.tone} size={tall ? 44 : 48} style={{ color: ink2, fontWeight: 800 }}>{p.centreText}</Body></Rise>
        </div>
      )}
      {snap && p.snapText && t >= snapAt && (
        <div style={{ position: "absolute", left: 0, width: l.W, top: l.y1 - 40, textAlign: "center" }}>
          <Rise at={snapAt + 0.3}><Body tone={s.tone} size={tall ? 44 : 48} style={{ color: C.red, fontWeight: 800 }}>{p.snapText}</Body></Rise>
        </div>
      )}
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   DAYCOUNTER   props: kicker, value (dollars in one day), cue (the clock starts), dur, valueText (big text once counted),
                       items[{icon, label, cue}] (small things the money isn't spent on), source
   A clock face spins through one day while a counter climbs to the day's bill.
   ===================================================================================== */
export const DayCounter: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const at = when(s, p.cue, 0, 1, 0.3);
  const dur = p.dur ?? 2.8;
  const k = prog(t, at, dur, ease.inOut);
  const value: number = p.value;
  const size = l.tall ? 360 : 400;
  const hours = k * 24;
  const r = size / 2;
  const items: any[] = p.items ?? [];
  const inn = pop(t, fps, s.t0 + 0.15, { damping: 16 });
  const tall = l.tall;
  return (
    <AbsoluteFill>
      <KickerRow s={s} text={p.kicker} />
      <div style={{ position: "absolute", left: tall ? l.cx - r : l.x0 + 60, top: tall ? l.y0 + 90 : l.cy - r + 10, width: size, height: size, transform: `scale(${inn})` }}>
        <svg width={size} height={size}>
          <circle cx={r} cy={r} r={r - 8} fill={panel(s.tone)} stroke={line(s.tone)} strokeWidth={6} />
          <path d={`M${r},${r} L${r},${16} A${r - 16},${r - 16} 0 ${k > 0.5 ? 1 : 0} 1 ${r + (r - 16) * Math.sin(k * 2 * Math.PI)},${r - (r - 16) * Math.cos(k * 2 * Math.PI)} Z`} fill="rgba(227,70,59,0.28)" />
          {Array.from({ length: 12 }).map((_, i) => (
            <line key={i} x1={r + (r - 30) * Math.sin((i / 12) * 2 * Math.PI)} y1={r - (r - 30) * Math.cos((i / 12) * 2 * Math.PI)} x2={r + (r - 52) * Math.sin((i / 12) * 2 * Math.PI)} y2={r - (r - 52) * Math.cos((i / 12) * 2 * Math.PI)} stroke={sub(s.tone)} strokeWidth={6} strokeLinecap="round" />
          ))}
          <g transform={`translate(${r},${r}) rotate(${hours * 30})`}><line x1={0} y1={0} x2={0} y2={-(r * 0.48)} stroke={ink(s.tone)} strokeWidth={14} strokeLinecap="round" /></g>
          <g transform={`translate(${r},${r}) rotate(${hours * 360})`}><line x1={0} y1={0} x2={0} y2={-(r * 0.72)} stroke={C.red} strokeWidth={8} strokeLinecap="round" /></g>
          <circle cx={r} cy={r} r={14} fill={ink(s.tone)} />
        </svg>
        <div style={{ textAlign: "center", marginTop: 14, fontFamily: F.body, fontWeight: 800, fontSize: 28, letterSpacing: 4, color: sub(s.tone), textTransform: "uppercase" }}>{Math.min(24, Math.floor(hours))} hours</div>
      </div>
      <div style={{ position: "absolute", left: tall ? l.x0 : l.x0 + size + 160, width: tall ? l.w : l.x1 - (l.x0 + size + 160), top: tall ? l.y0 + size + 190 : l.cy - 190, textAlign: tall ? "center" : "left" }}>
        <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: tall ? 120 : 150, letterSpacing: -3, color: C.red, fontVariantNumeric: "tabular-nums", lineHeight: 1 }}>
          ${k >= 1 && p.valueText ? p.valueText : fmt((value * k) / 1e9, 2) + "bn"}
        </div>
        <Body tone={s.tone} size={tall ? 40 : 44} style={{ color: ink(s.tone), fontWeight: 700, marginTop: 14 }}>{p.text ?? "in interest, every single day"}</Body>
        <div style={{ display: "flex", gap: 46, marginTop: 50, justifyContent: tall ? "center" : "flex-start" }}>
          {items.map((it, i) => {
            const ia = when(s, it.cue);
            const g = pop(t, fps, ia, { damping: 14 });
            if (t < ia) return null;
            return (
              <div key={i} style={{ display: "flex", alignItems: "center", gap: 16, transform: `scale(${g})`, opacity: 0.95 }}>
                <div style={{ position: "relative" }}>
                  <Icon name={it.icon} size={84} />
                  <svg width={96} height={96} style={{ position: "absolute", left: -6, top: -6 }}><line x1={10} y1={86} x2={86} y2={10} stroke={C.red} strokeWidth={8} strokeLinecap="round" /></svg>
                </div>
                <Body tone={s.tone} size={34} style={{ color: ink(s.tone), fontWeight: 800 }}>{it.label}</Body>
              </div>
            );
          })}
        </div>
      </div>
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   GROUPGRID    props: kicker, groups[{value, color, label, cue}] (squares light up group by group, in order),
                       source
   100 squares = the whole; each group lights its share in its own colour, with a legend beside it.
   ===================================================================================== */
export const GroupGrid: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const groups: any[] = p.groups;
  const size = l.tall ? 460 : 620; // tall: leaves room for five legend rows above the captions
  const g = size * 0.012, cell = (size - g * 9) / 10;
  const off = s.tone === "navy" ? "rgba(244,239,230,0.10)" : "rgba(14,26,43,0.09)";
  let start = 0, prevEnd = -1;
  const spans = groups.map((gr, i) => {
    const dur = gr.dur ?? Math.min(1.6, Math.max(0.5, gr.value / 30));
    // a group with no cue follows the one before it; only the first falls back to the scene start
    const at = gr.cue || prevEnd < 0 ? when(s, gr.cue, i, groups.length) : prevEnd + 0.15;
    prevEnd = at + dur;
    const sp = { from: start, to: start + gr.value, at, dur, col: colour(gr.color) };
    start += gr.value;
    return sp;
  });
  const rects: React.ReactNode[] = [];
  for (let i = 0; i < 100; i++) {
    const x = (i % 10) * (cell + g), y = Math.floor(i / 10) * (cell + g);
    rects.push(<rect key={`o${i}`} x={x} y={y} width={cell} height={cell} rx={cell * 0.16} fill={off} />);
    const sp = spans.find((q) => i >= q.from && i < q.to);
    if (!sp) continue;
    const lit = (sp.to - sp.from) * prog(t, sp.at, sp.dur, ease.inOut);
    const f = clamp01(lit - (i - sp.from));
    if (f > 0) rects.push(<rect key={`l${i}`} x={x} y={y} width={cell * f} height={cell} rx={cell * 0.16} fill={sp.col} />);
  }
  const inn = pop(t, fps, s.t0 + 0.15, { damping: 18 });
  return (
    <AbsoluteFill>
      <KickerRow s={s} text={p.kicker} />
      <div style={{ position: "absolute", left: l.tall ? l.cx - size / 2 : l.x0 + 40, top: l.tall ? l.y0 + 90 : l.cy - size / 2 + 30, transform: `scale(${inn})` }}>
        <svg width={size} height={size} style={{ display: "block" }}>{rects}</svg>
      </div>
      <div style={{ position: "absolute", left: l.tall ? l.x0 + 40 : l.x0 + size + 140, top: l.tall ? l.y0 + size + 100 : l.cy - 200, display: "flex", flexDirection: "column", gap: l.tall ? 14 : 30 }}>
        {groups.map((gr, i) => (
          <Rise key={i} at={spans[i].at} from="left" dist={30}>
            <div style={{ display: "flex", alignItems: "center", gap: 24 }}>
              <div style={{ width: 46, height: 46, borderRadius: 10, background: colour(gr.color), flexShrink: 0 }} />
              <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 46 : 54, color: colour(gr.color), width: l.tall ? 120 : 140 }}>{gr.big ?? `${gr.value}%`}</div>
              <Body tone={s.tone} size={l.tall ? 34 : 38} style={{ color: ink(s.tone), fontWeight: 700 }}>{gr.label}</Body>
            </div>
          </Rise>
        ))}
      </div>
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   RATES        props: kicker, rows[{value, label, cue}] (each row counts up to its whole-dollar value as it arrives,
                       and each is bigger than the one before, so the smallest unit hits hardest),
                       since {cue, rate, label} (a live meter: rate dollars a second × seconds since the Short began),
                       source
   Made for the "$3 billion a day" Short (owner, 6 December 2026): the day, then the hour, then the second.
   ===================================================================================== */
export const Rates: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const rows: any[] = p.rows ?? [];
  const tall = l.tall;
  const sizes = tall ? [72, 96, 150] : [70, 92, 140];
  const money = (v: number) => "$" + Math.round(v).toLocaleString("en-US");
  const since = p.since;
  const sAt = since ? when(s, since.cue, 0, 1, 0.2) : 0;
  return (
    <AbsoluteFill>
      <KickerRow s={s} text={p.kicker} />
      {rows.length > 0 && (
        <div style={{ position: "absolute", left: l.x0, width: l.w, top: tall ? l.y0 + 150 : l.y0 + 90, display: "flex", flexDirection: "column", alignItems: "center", gap: tall ? 80 : 40 }}>
          {rows.map((r, i) => {
            const at = r.cue ? when(s, r.cue) : s.t0 + 0.1;
            if (t < at) return null;
            const g = pop(t, fps, at, { damping: 13 });
            const k = r.cue ? prog(t, at, 0.9, ease.out) : 1;
            const big = sizes[Math.min(i, sizes.length - 1)];
            const last = i === rows.length - 1;
            return (
              <div key={i} style={{ textAlign: "center", transform: `scale(${g})` }}>
                <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: big, letterSpacing: -2, lineHeight: 1, color: last ? C.red : C.yellow, fontVariantNumeric: "tabular-nums" }}>{money(r.value * k)}</div>
                <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: tall ? 34 + i * 6 : 34, letterSpacing: 5, textTransform: "uppercase", color: ink(s.tone), marginTop: 10 }}>{r.label}</div>
              </div>
            );
          })}
        </div>
      )}
      {since && t >= sAt && (
        <div style={{ position: "absolute", left: l.x0, width: l.w, top: tall ? l.cy - 200 : l.cy - 170, textAlign: "center", transform: `scale(${pop(t, fps, sAt, { damping: 14 })})` }}>
          <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: tall ? 36 : 38, letterSpacing: 5, textTransform: "uppercase", color: sub(s.tone) }}>{since.label}</div>
          <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: tall ? 160 : 190, letterSpacing: -4, lineHeight: 1.1, color: C.red, fontVariantNumeric: "tabular-nums", marginTop: 20 }}>{money(since.rate * t)}</div>
          <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: tall ? 34 : 38, color: ink(s.tone), marginTop: 18 }}>{since.sub ?? "and counting"}</div>
        </div>
      )}
      <Source s={s} />
    </AbsoluteFill>
  );
};
