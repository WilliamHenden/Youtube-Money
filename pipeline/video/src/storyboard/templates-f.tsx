import React from "react";
import { AbsoluteFill } from "remotion";
import { lerp, pop, useT } from "../lib/anim";
import { Body, C, F, Kicker, Rise, Source, Template, clamp01, colour, ease, fmt, ink, prog, sub, useL, when } from "./kit";

/* Templates made for the Dubai video (December 2026): payslip, receipt, stamps, owners, deadline, nameplate.
   Each has a wide (16:9) and a tall (9:16) layout. */

const MONO = "'DejaVu Sans Mono', 'Courier New', monospace";

const Top: React.FC<{ s: any; text?: string }> = ({ s, text }) => {
  const l = useL();
  if (!text) return null;
  return (
    <div style={{ position: "absolute", left: l.x0, top: l.y0 - 40, width: l.w, textAlign: "center" }}>
      <Rise at={s.t0 + 0.2} from="down" dist={24}><Kicker>{text}</Kicker></Rise>
    </div>
  );
};

/** A rubber stamp that slams down: big text in a bordered, slightly rotated box. */
export const Stamp: React.FC<{ at: number; text: string; color?: string; size: number; rot?: number; small?: string }> = ({ at, text, color = C.red, size, rot = -8, small }) => {
  const { t, fps } = useT();
  if (t < at) return null;
  const k = pop(t, fps, at, { damping: 12, stiffness: 260 });
  const sc = lerp(2.2, 1, Math.min(1, k));
  return (
    <div style={{ transform: `rotate(${rot}deg) scale(${sc})`, opacity: clamp01((t - at) * 8), border: `${size * 0.08}px solid ${color}`, borderRadius: size * 0.16, padding: `${size * 0.08}px ${size * 0.3}px`, color, fontFamily: F.head, fontWeight: 900, fontSize: size, letterSpacing: size * 0.04, lineHeight: 1, textAlign: "center", background: "rgba(255,255,255,0.04)", whiteSpace: "nowrap", boxShadow: `0 0 0 ${size * 0.03}px rgba(0,0,0,0.05)` }}>
      {text}
      {small && <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: size * 0.28, letterSpacing: 1, marginTop: size * 0.08 }}>{small}</div>}
    </div>
  );
};

/* =====================================================================================
   PAYSLIP      props: kicker, salary (text, e.g. "AED 30,000"), taxFrom (the income-tax figure the line counts down
                       from; 0 shows 0.00 throughout), cue (the line reaches zero and the stamp lands), stamp (e.g. "AED 0"),
                       note (small print under the payslip), fast (Shorts: everything happens in the first second)
   An example monthly payslip whose income-tax line counts down to 0.00 and gets stamped.
   ===================================================================================== */
export const Payslip: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const inAt = s.t0 + 0.05;
  const zeroAt = p.cue ? when(s, p.cue) : s.t0 + (p.fast ? 0.6 : 1.4);
  const countStart = p.fast ? s.t0 + 0.15 : Math.max(s.t0 + 0.5, zeroAt - 1.6);
  const k = prog(t, countStart, Math.max(0.3, zeroAt - countStart), ease.inOut);
  const tax = (p.taxFrom ?? 0) * (1 - k);
  const g = pop(t, fps, inAt, { damping: 18 });
  const w = l.tall ? 860 : 980, fs = l.tall ? 40 : 42;
  const row = (label: string, value: React.ReactNode, hot = false) => (
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", padding: `${l.tall ? 22 : 20}px 0`, borderBottom: "2px dashed rgba(14,26,43,0.15)" }}>
      <span style={{ fontFamily: F.body, fontWeight: 700, fontSize: fs, color: hot ? C.navy : C.mutedDark }}>{label}</span>
      <span style={{ fontFamily: MONO, fontWeight: 700, fontSize: fs * 1.05, color: hot ? (k >= 1 ? C.green : C.red) : C.navy }}>{value}</span>
    </div>
  );
  return (
    <AbsoluteFill>
      <Top s={s} text={p.kicker} />
      <div style={{ position: "absolute", left: l.cx - w / 2, top: l.tall ? l.y0 + 120 : l.y0 + 60, width: w, transform: `scale(${g}) rotate(${lerp(-3, -1, g)}deg)`, background: "#FBF8F2", borderRadius: 22, padding: l.tall ? "40px 50px" : "36px 56px", boxShadow: "0 30px 70px rgba(0,0,0,0.45)" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 14 }}>
          <span style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 52 : 54, color: C.navy, letterSpacing: 4 }}>PAYSLIP</span>
          <span style={{ fontFamily: F.body, fontWeight: 700, fontSize: 28, color: C.mutedDark }}>Dubai · monthly</span>
        </div>
        {row("Salary", p.salary ?? "AED 30,000")}
        {row("Income tax", `AED ${fmt(tax, 2)}`, true)}
        {row("Take-home pay", p.salary ?? "AED 30,000")}
        <div style={{ position: "absolute", left: 0, right: 0, bottom: l.tall ? -150 : -140, display: "flex", justifyContent: "center" }}>
          <Stamp at={zeroAt + 0.05} text={p.stamp ?? "AED 0"} size={l.tall ? 96 : 110} color={C.green} rot={-10} small="INCOME TAX" />
        </div>
      </div>
      {p.note && (
        <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.tall ? l.y0 + 760 : l.y1 - 10, textAlign: "center", opacity: prog(t, s.t0 + 0.8, 0.5) }}>
          <Body tone={s.tone} size={l.tall ? 28 : 26} style={{ color: sub(s.tone) }}>{p.note}</Body>
        </div>
      )}
    </AbsoluteFill>
  );
};

/* =====================================================================================
   RECEIPT      props: header (e.g. "DUBAI"), sub, items[{label, value, cue, zero}] (items without a cue are already
                       printed when the scene opens; with a cue they print on that word), pullCue (the camera pulls back
                       and blank lines keep printing off the bottom: "lots of small charges"), note
   A till receipt, the Dubai video's signature graphic. The income-tax line at the top reads 0.00.
   ===================================================================================== */
export const Receipt: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const items: any[] = p.items ?? [];
  const w = l.tall ? 880 : 1100;
  const rowH = l.tall ? 96 : 84;
  const fs = l.tall ? 34 : 36;
  const pullAt = p.pullCue ? when(s, p.pullCue) : Infinity;
  const pull = prog(t, pullAt, 2.2, ease.inOut);
  const g = pop(t, fps, s.t0 + 0.05, { damping: 20 });
  const shownAt = items.map((it, i) => (it.cue ? when(s, it.cue) : s.t0 + 0.1 + i * 0.02));
  // the paper grows as each line prints
  let height = (l.tall ? 210 : 170) + 30;
  items.forEach((_, i) => { height += rowH * prog(t, shownAt[i] - 0.15, 0.35); });
  const extra = pull > 0 ? 14 : 0;
  height += extra * rowH * pull;
  const scale = lerp(1, l.tall ? 0.62 : 0.55, pull);
  const top = l.tall ? l.y0 + 10 : l.y0 - 20;
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: l.cx - w / 2, top, width: w, transformOrigin: "50% 0%", transform: `scale(${g * scale}) translateY(${-pull * 40}px)` }}>
        <div style={{ background: "#FFFFFF", padding: l.tall ? "36px 54px 20px" : "28px 50px 16px", height, overflow: "hidden", boxShadow: "0 30px 70px rgba(14,26,43,0.28)", position: "relative",
          WebkitMaskImage: "linear-gradient(to bottom, black 92%, rgba(0,0,0,0.0) 100%)" }}>
          <div style={{ textAlign: "center", fontFamily: MONO, fontWeight: 700, fontSize: l.tall ? 66 : 58, color: C.navy, letterSpacing: 10 }}>{p.header ?? "DUBAI"}</div>
          <div style={{ textAlign: "center", fontFamily: MONO, fontSize: l.tall ? 28 : 24, color: C.mutedDark, marginTop: 4 }}>{p.sub ?? "Your stay, itemised"}</div>
          <div style={{ borderTop: "3px dashed rgba(14,26,43,0.3)", margin: l.tall ? "22px 0 6px" : "16px 0 4px" }} />
          {items.map((it, i) => {
            const k = prog(t, shownAt[i] - 0.15, 0.35);
            if (k <= 0) return null;
            const fresh = it.cue ? clamp01(1 - (t - shownAt[i]) / 1.6) : 0;
            return (
              <div key={i} style={{ height: rowH * k, overflow: "hidden", display: "flex", justifyContent: "space-between", alignItems: "center", gap: 20, background: fresh > 0 ? `rgba(245,184,61,${0.28 * fresh})` : undefined, margin: "0 -14px", padding: "0 14px", borderRadius: 8 }}>
                <span style={{ fontFamily: MONO, fontSize: fs, color: C.navy, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>{it.label}</span>
                <span style={{ fontFamily: MONO, fontWeight: 700, fontSize: fs * 1.05, color: it.zero ? C.green : C.navy, whiteSpace: "nowrap" }}>{it.value}</span>
              </div>
            );
          })}
          {Array.from({ length: extra }).map((_, i) => {
            const k = prog(t, pullAt + 0.3 + i * 0.12, 0.3);
            if (k <= 0) return null;
            const r1 = 0.35 + ((i * 37) % 30) / 100, r2 = 0.12 + ((i * 53) % 10) / 100;
            return (
              <div key={`x${i}`} style={{ height: rowH * k, display: "flex", justifyContent: "space-between", alignItems: "center", opacity: 0.55 }}>
                <div style={{ width: `${r1 * 100}%`, height: fs * 0.55, background: "rgba(14,26,43,0.18)", borderRadius: 6 }} />
                <div style={{ width: `${r2 * 100}%`, height: fs * 0.55, background: "rgba(14,26,43,0.22)", borderRadius: 6 }} />
              </div>
            );
          })}
        </div>
        {/* zig-zag torn edge */}
        <svg width={w} height={22} style={{ display: "block" }} viewBox={`0 0 ${w} 22`} preserveAspectRatio="none">
          <path d={`M0,0 ${Array.from({ length: 40 }).map((_, i) => `L${((i + 0.5) * w) / 40},22 L${((i + 1) * w) / 40},0`).join(" ")} Z`} fill="#FFFFFF" />
        </svg>
      </div>
      {pull > 0 && (
        <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.tall ? l.y1 - 190 : l.y1 - 120, textAlign: "center", opacity: pull }}>
          <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 62 : 64, color: ink(s.tone) }}>Lots of small charges</div>
        </div>
      )}
      {p.note && pull <= 0 && (
        <div style={{ position: "absolute", left: l.x0, width: l.w, ...(l.tall ? { bottom: l.H - l.y1 + 4 } : { top: l.y1 + 4 }), textAlign: "center", opacity: prog(t, s.t0 + 0.8, 0.5) }}>
          <Body tone={s.tone} size={l.tall ? 26 : 24} style={{ color: sub(s.tone) }}>{p.note}</Body>
        </div>
      )}
    </AbsoluteFill>
  );
};

/* =====================================================================================
   STAMPS       props: sign (e.g. "TAX-FREE"), peelCue (a corner of the sign starts to peel), stamps[{big, year, text, cue}],
                       source
   A shiny "TAX-FREE" sticker; its corner peels, then each new tax is stamped below it in turn.
   ===================================================================================== */
export const Stamps: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const st: any[] = p.stamps ?? [];
  const peelAt = p.peelCue ? when(s, p.peelCue) : s.t0 + 0.8;
  const peel = prog(t, peelAt + 0.3, 1.4, ease.inOut);
  const g = pop(t, fps, s.t0 + 0.1, { damping: 14 });
  const sw = l.tall ? 760 : 900, sh = l.tall ? 220 : 220;
  const fold = 130 * peel;
  // after the stamps start, the sign moves up and shrinks to make room
  const firstAt = st.length ? when(s, st[0].cue, 0, st.length) : Infinity;
  const up = prog(t, firstAt - 0.4, 0.7, ease.inOut);
  const signTop = lerp(l.cy - sh / 2 - (l.tall ? 120 : 40), l.y0 - (l.tall ? 0 : 20), up);
  const signScale = lerp(1, l.tall ? 0.72 : 0.62, up);
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: l.cx - sw / 2, top: signTop, width: sw, height: sh, transform: `scale(${g * signScale}) rotate(${lerp(-2, -4, peel)}deg)`, transformOrigin: "50% 0%" }}>
        <div style={{ position: "absolute", inset: 0, borderRadius: 28, background: `linear-gradient(135deg, ${C.yellow}, #FFE39A 45%, ${C.amber})`, boxShadow: "0 24px 60px rgba(0,0,0,0.45)", display: "flex", alignItems: "center", justifyContent: "center",
          clipPath: `polygon(0 0, ${sw - fold}px 0, ${sw}px ${fold}px, 100% 100%, 0 100%)` }}>
          <span style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 120 : 132, letterSpacing: 6, color: C.navy }}>{p.sign ?? "TAX-FREE"}</span>
        </div>
        {fold > 1 && (
          <svg style={{ position: "absolute", left: sw - fold, top: 0, overflow: "visible" }} width={fold} height={fold}>
            <path d={`M0,0 L${fold},${fold} L${fold * 0.12},${fold * 0.88} Z`} fill="#C9C1B2" />
            <path d={`M0,0 L${fold},${fold} L${fold * 0.12},${fold * 0.88} Z`} fill="rgba(0,0,0,0.18)" transform={`translate(6,10)`} />
          </svg>
        )}
      </div>
      <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.tall ? l.y0 + 230 : l.cy - 90, display: "flex", flexDirection: l.tall ? "column" : "row", alignItems: "center", justifyContent: "center", gap: l.tall ? 46 : 20 }}>
        {st.map((x, i) => {
          const at = when(s, x.cue, i, st.length);
          return (
            <div key={i} style={{ width: l.tall ? 820 : 520, display: "flex", flexDirection: "column", alignItems: "center", minHeight: l.tall ? 230 : 300 }}>
              <Stamp at={at} text={x.big} size={l.tall ? 76 : (String(x.big).length > 10 ? 50 : 62)} color={C.red} rot={[-6, 4, -3][i % 3]} small={x.year} />
              <Rise at={at + 0.35} style={{ marginTop: 22 }}>
                <Body tone={s.tone} size={l.tall ? 34 : 32} style={{ textAlign: "center", color: ink(s.tone) }}>{x.text}</Body>
              </Rise>
            </div>
          );
        })}
      </div>
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   OWNERS       props: kicker, nodes[{id, label, sub, parent, cue, delay, color}], source
   An ownership tree: each company's name card drops in on its cue and a line draws from its owner.
   Nodes without a cue are there from the start. Levels run top to bottom.
   ===================================================================================== */
export const Owners: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const nodes: any[] = p.nodes ?? [];
  const depth: Record<string, number> = {};
  const dOf = (n: any): number => (n.parent ? (depth[n.parent] ?? 0) + 1 : 0);
  nodes.forEach((n) => { depth[n.id] = dOf(n); });
  const levels = Math.max(...Object.values(depth)) + 1;
  const byLevel: any[][] = Array.from({ length: levels }, () => []);
  nodes.forEach((n) => byLevel[depth[n.id]].push(n));
  const cw = l.tall ? 860 : 900, ch = l.tall ? 150 : 118;
  const areaTop = l.y0 + (p.kicker ? 50 : 0), areaH = l.h - (p.kicker ? 70 : 0);
  const gapY = levels > 1 ? Math.min((areaH - ch * levels) / (levels - 1), l.tall ? 120 : 90) : 0;
  const totalH = ch * levels + gapY * (levels - 1);
  const y0 = areaTop + (areaH - totalH) / 2;
  const pos: Record<string, { x: number; y: number; at: number }> = {};
  byLevel.forEach((row, d) => {
    row.forEach((n, i) => {
      const x = l.cx + (i - (row.length - 1) / 2) * (cw + 60);
      const at = (n.cue ? when(s, n.cue) : s.t0 + 0.2 + d * 0.15) + (n.delay ?? 0);
      pos[n.id] = { x, y: y0 + d * (ch + gapY), at };
    });
  });
  return (
    <AbsoluteFill>
      <Top s={s} text={p.kicker} />
      <svg style={{ position: "absolute", left: 0, top: 0 }} width={l.W} height={l.H}>
        {nodes.filter((n) => n.parent && pos[n.parent]).map((n) => {
          const a = pos[n.parent], b = pos[n.id];
          const k = prog(t, b.at - 0.1, 0.5);
          const y1 = a.y + ch, y2 = lerp(y1, b.y, k);
          return <line key={n.id} x1={a.x} y1={y1} x2={a.x} y2={y2} stroke={s.tone === "navy" ? C.muted : C.mutedDark} strokeWidth={6} strokeDasharray="2 12" strokeLinecap="round" />;
        })}
      </svg>
      {nodes.map((n) => {
        const q = pos[n.id];
        const g = pop(t, fps, q.at, { damping: 15 });
        if (t < q.at - 0.02) return null;
        const col = colour(n.color, depth[n.id] === 0 ? C.navy3 : C.blue);
        return (
          <div key={n.id} style={{ position: "absolute", left: q.x - cw / 2, top: q.y, width: cw, height: ch, transform: `scale(${g})`, background: s.tone === "navy" ? C.navy2 : "#FFFFFF", borderRadius: 22, border: `4px solid ${col}`, boxShadow: "0 16px 40px rgba(0,0,0,0.25)", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
            <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: (l.tall ? 50 : 44) * (String(n.label).length > 22 ? 0.8 : 1), color: ink(s.tone), textAlign: "center", lineHeight: 1.05, padding: "0 20px" }}>{n.label}</div>
            {n.sub && <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: l.tall ? 30 : 26, color: sub(s.tone), marginTop: 6 }}>{n.sub}</div>}
          </div>
        );
      })}
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   DEADLINE     props: kicker, date {day, month, year} (a desk-calendar page), countdown {from, to, cue, dur, label},
                       bill {title, amount, due} (a bill pinned up), paid {cue, text, by} (PAID is stamped on the bill),
                       cards[{big, text, cue, color}], source
   The 2009 debt crisis: a calendar page, a bill coming due, a countdown and, in the end, a PAID stamp.
   ===================================================================================== */
export const Deadline: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const cards: any[] = p.cards ?? [];
  const calW = l.tall ? 330 : 420, calH = l.tall ? 360 : 460;
  const calX = l.tall ? l.cx - calW / 2 : l.x0 + 60, calY = l.tall ? l.y0 + 40 : l.cy - calH / 2 + 20;
  const g = pop(t, fps, s.t0 + 0.1, { damping: 16 });
  const cd = p.countdown;
  const cdAt = cd ? when(s, cd.cue) : 0;
  const cdVal = cd ? Math.round(lerp(cd.from, cd.to, prog(t, cdAt, cd.dur ?? 3, ease.inOut))) : 0;
  const colX = l.tall ? l.x0 + 20 : calX + calW + 110, colW = l.tall ? l.w - 40 : l.x1 - (calX + calW + 110);
  const colY = l.tall ? calY + calH + 50 : l.y0 + 20;
  const paidAt = p.paid ? when(s, p.paid.cue) : Infinity;
  return (
    <AbsoluteFill>
      <Top s={s} text={p.kicker} />
      {p.date && (
        <div style={{ position: "absolute", left: calX, top: calY, width: calW, height: calH, transform: `scale(${g}) rotate(-2deg)`, borderRadius: 26, overflow: "hidden", background: "#FFFFFF", boxShadow: "0 26px 60px rgba(0,0,0,0.42)" }}>
          <div style={{ height: calH * 0.24, background: C.red, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: F.head, fontWeight: 900, fontSize: calH * 0.13, color: "#fff", letterSpacing: 8 }}>{p.date.month}</div>
          <div style={{ height: calH * 0.56, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: F.head, fontWeight: 900, fontSize: calH * 0.46, color: C.navy, lineHeight: 1 }}>{p.date.day}</div>
          <div style={{ textAlign: "center", fontFamily: F.head, fontWeight: 800, fontSize: calH * 0.1, color: C.mutedDark }}>{p.date.year}</div>
        </div>
      )}
      <div style={{ position: "absolute", left: colX, top: colY, width: colW, height: l.tall ? l.y1 - colY : l.h - 20, display: "flex", flexDirection: "column", justifyContent: l.tall ? "flex-start" : "center", gap: l.tall ? 26 : 30 }}>
        {cd && (
          <Rise at={s.t0 + 0.3}>
            <div style={{ display: "flex", alignItems: "baseline", gap: 24, justifyContent: l.tall ? "center" : "flex-start" }}>
              <span style={{ fontFamily: MONO, fontWeight: 700, fontSize: l.tall ? 130 : 150, color: cdVal <= 0 ? C.red : C.yellow, fontVariantNumeric: "tabular-nums", minWidth: l.tall ? 170 : 200, textAlign: "right" }}>{String(Math.max(0, cdVal)).padStart(2, "0")}</span>
              <span style={{ fontFamily: F.head, fontWeight: 800, fontSize: l.tall ? 46 : 50, color: ink(s.tone) }}>{cd.label ?? "days to go"}</span>
            </div>
          </Rise>
        )}
        {p.bill && (
          <Rise at={s.t0 + 0.35} from="right">
            <div style={{ position: "relative", background: "#FBF8F2", borderRadius: 18, padding: l.tall ? "26px 34px" : "26px 38px", boxShadow: "0 20px 46px rgba(0,0,0,0.35)", borderLeft: `14px solid ${C.red}` }}>
              <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: l.tall ? 32 : 30, color: C.mutedDark, letterSpacing: 2, textTransform: "uppercase" }}>{p.bill.title}</div>
              <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 84 : 86, color: C.navy, lineHeight: 1.1 }}>{p.bill.amount}</div>
              <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: l.tall ? 32 : 30, color: C.red }}>{p.bill.due}</div>
              {p.paid && (
                <div style={{ position: "absolute", right: l.tall ? 20 : 40, top: l.tall ? 30 : 34 }}>
                  <Stamp at={paidAt} text={p.paid.text ?? "PAID"} size={l.tall ? 86 : 96} color={C.green} rot={-12} />
                </div>
              )}
            </div>
          </Rise>
        )}
        {p.paid?.by && (
          <Rise at={paidAt + 0.4}><Body tone={s.tone} size={l.tall ? 34 : 34} style={{ color: C.green, fontWeight: 800, textAlign: l.tall ? "center" : "left" }}>{p.paid.by}</Body></Rise>
        )}
        {cards.map((c, i) => {
          const at = when(s, c.cue, i, cards.length);
          return (
            <Rise key={i} at={at} from="right">
              <div style={{ display: "flex", alignItems: "baseline", gap: 26, flexWrap: l.tall ? "wrap" : "nowrap", justifyContent: l.tall ? "center" : "flex-start" }}>
                <span style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 74 : 72, color: colour(c.color, C.yellow), whiteSpace: "nowrap" }}>{c.big}</span>
                <span style={{ fontFamily: F.body, fontWeight: 700, fontSize: l.tall ? 34 : 34, color: ink(s.tone), lineHeight: 1.2, textAlign: l.tall ? "center" : "left" }}>{c.text}</span>
              </div>
            </Rise>
          );
        })}
      </div>
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   NAMEPLATE    props: kicker, from (e.g. "BURJ DUBAI"), to (e.g. "BURJ KHALIFA"), cue (the letters flip),
                       card {name, role, cue} (a name card under the plate)
   A split-flap nameplate: on the cue its letters flip, one after another, to the new name.
   ===================================================================================== */
export const Nameplate: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const from: string = p.from ?? "", to: string = p.to ?? from;
  const n = Math.max(from.length, to.length);
  const a = from.padEnd(n, " "), b = to.padEnd(n, " ");
  const flipAt = p.cue ? when(s, p.cue) : Infinity;
  const cell = Math.min(l.tall ? 74 : 122, (l.w - 40) / n - 10);
  const g = pop(t, fps, s.t0 + 0.1, { damping: 16 });
  const done = t > flipAt + n * 0.07 + 0.4;
  return (
    <AbsoluteFill>
      <Top s={s} text={p.kicker} />
      <div style={{ position: "absolute", left: 0, width: l.W, top: l.tall ? l.y0 + 260 : l.cy - cell * 1.1 - 40, display: "flex", justifyContent: "center", gap: cell * 0.1, transform: `scale(${g})` }}>
        {Array.from({ length: n }).map((_, i) => {
          const at = flipAt + i * 0.07;
          const k = clamp01((t - at) / 0.22);
          const ch = k < 0.5 ? a[i] : b[i];
          const sy = Math.abs(Math.cos(k * Math.PI));
          const blank = ch === " ";
          return (
            <div key={i} style={{ width: cell, height: cell * 1.45, borderRadius: cell * 0.1, background: blank ? "transparent" : "#0A121E", boxShadow: blank ? undefined : "0 12px 26px rgba(0,0,0,0.5), inset 0 -2px 0 rgba(255,255,255,0.06)", position: "relative", display: "flex", alignItems: "center", justifyContent: "center", overflow: "hidden" }}>
              {!blank && <div style={{ position: "absolute", left: 0, right: 0, top: "50%", height: 2, background: "rgba(0,0,0,0.6)" }} />}
              <span style={{ fontFamily: F.head, fontWeight: 900, fontSize: cell * 1.05, color: done || (k > 0.5) ? C.yellow : C.cream, transform: `scaleY(${k > 0 && k < 1 ? sy : 1})`, lineHeight: 1 }}>{blank ? "" : ch}</span>
            </div>
          );
        })}
      </div>
      {done && p.to && p.to !== p.from && (
        <div style={{ position: "absolute", left: 0, width: l.W, top: l.tall ? l.y0 + 260 - 90 : l.cy - cell * 1.1 - 120, textAlign: "center", opacity: prog(t, flipAt + n * 0.07 + 0.4, 0.4) }}>
          <Kicker color={C.muted}>Renamed</Kicker>
        </div>
      )}
      {p.card && (
        <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.tall ? l.y0 + 260 + cell * 1.45 + 120 : l.cy + cell * 0.6 + 60, display: "flex", justifyContent: "center" }}>
          <Rise at={when(s, p.card.cue)}>
            <div style={{ background: C.navy2, border: `3px solid ${C.yellow}`, borderRadius: 22, padding: l.tall ? "26px 34px" : "24px 50px", textAlign: "center", boxShadow: "0 18px 44px rgba(0,0,0,0.4)" }}>
              <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 46 : 52, color: C.cream }}>{p.card.name}</div>
              <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: l.tall ? 32 : 32, color: C.yellow, marginTop: 8 }}>{p.card.role}</div>
            </div>
          </Rise>
        </div>
      )}
    </AbsoluteFill>
  );
};
