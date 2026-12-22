import React from "react";
import { AbsoluteFill } from "remotion";
import { lerp, pop, useT } from "../lib/anim";
import { Body, C, F, Kicker, Rise, Source, Template, clamp01, ease, fmt, ink, prog, sub, useL, when } from "./kit";
import { Stamp } from "./templates-f";

/* Templates made for the Singapore video (December 2026): leaseclock, cpf. Wide (16:9) and tall (9:16) layouts. */

/* =====================================================================================
   LEASECLOCK   props: kicker, total (lease length in years, default 99), start (the year the lease began, optional),
                       from (years gone when the scene opens, default 0),
                       steps [{to, cue, dur}] (the hand sweeps to "to" years gone on each cue),
                       marks [{at, label, cue}] (a notch on the dial at "at" years, with a label),
                       endText (shown when the hand reaches the end, e.g. "Back to the state"), endCue (forces the end),
                       caption (small text under the dial)
   A 99-year lease as a clock face: the filled arc is the years gone, the hand sweeps on each cue, and the centre counts
   the years left. When it reaches the end, the dial turns red and endText lands.
   ===================================================================================== */
export const LeaseClock: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const total: number = p.total ?? 99;
  const steps: any[] = p.steps ?? [];
  const marks: any[] = p.marks ?? [];
  // years gone at time t
  let gone: number = p.from ?? 0;
  steps.forEach((st, i) => {
    const at = when(s, st.cue, i, steps.length);
    const k = prog(t, at, st.dur ?? 2.2, ease.inOut);
    if (k > 0) gone = lerp(gone, st.to, k);
  });
  const endAt = p.endCue ? when(s, p.endCue) : Infinity;
  if (t >= endAt) gone = lerp(gone, total, prog(t, endAt, 1.6, ease.inOut));
  const frac = clamp01(gone / total);
  const ended = frac >= 0.999;
  const R = l.tall ? 330 : 255;
  const cx = l.cx, cy = l.tall ? l.y0 + 120 + R : l.cy - 40;
  const g = pop(t, fps, s.t0 + 0.1, { damping: 15 });
  const ang = (f: number) => -Math.PI / 2 + f * Math.PI * 2;
  const pt = (f: number, r: number) => [cx + r * Math.cos(ang(f)), cy + r * Math.sin(ang(f))];
  const arc = (f: number, r: number) => {
    if (f <= 0) return "";
    const [x0, y0] = pt(0, r);
    const [x1, y1] = pt(Math.min(f, 0.9999), r);
    return `M ${x0} ${y0} A ${r} ${r} 0 ${f > 0.5 ? 1 : 0} 1 ${x1} ${y1}`;
  };
  const warn = frac > 0.6;
  const fill = ended ? C.red : C.yellow;
  const left = Math.max(0, Math.round(total - gone));
  const [hx, hy] = pt(frac, R);
  const endShown = ended ? prog(t, Math.max(endAt, s.t0), 0.5) : 0;
  return (
    <AbsoluteFill>
      {p.kicker && (
        <div style={{ position: "absolute", left: l.x0, top: l.y0 - 40, width: l.w, textAlign: "center" }}>
          <Rise at={s.t0 + 0.2} from="down" dist={24}><Kicker>{p.kicker}</Kicker></Rise>
        </div>
      )}
      <svg width={l.W} height={l.H} style={{ position: "absolute", left: 0, top: 0, transform: `scale(${g})`, transformOrigin: `${cx}px ${cy}px` }}>
        <circle cx={cx} cy={cy} r={R + 34} fill="#0A121E" stroke="rgba(255,255,255,0.08)" strokeWidth={4} />
        <circle cx={cx} cy={cy} r={R} fill="none" stroke="rgba(255,255,255,0.10)" strokeWidth={46} />
        <path d={arc(frac, R)} fill="none" stroke={fill} strokeWidth={46} strokeLinecap="butt" />
        {Array.from({ length: 10 }).map((_, i) => {
          const f = (i * 10) / total;
          const [a, b] = pt(f, R + 28), [c, d] = pt(f, R + 44);
          return <line key={i} x1={a} y1={b} x2={c} y2={d} stroke="rgba(255,255,255,0.45)" strokeWidth={4} />;
        })}
        {marks.map((m, i) => {
          const at = when(s, m.cue, i, marks.length);
          const o = prog(t, at, 0.4);
          const [a, b] = pt(m.at / total, R - 34), [c, d] = pt(m.at / total, R + 50);
          return <line key={i} x1={a} y1={b} x2={c} y2={d} stroke={C.cream} strokeWidth={8} opacity={o} />;
        })}
        {frac > 0.002 && !ended && <circle cx={hx} cy={hy} r={30} fill={C.cream} stroke="#0A121E" strokeWidth={6} />}
      </svg>
      {marks.map((m, i) => {
        const at = when(s, m.cue, i, marks.length);
        const [x, y] = pt(m.at / total, R + 92);
        const rightSide = x >= cx;
        return (
          <div key={i} style={{ position: "absolute", left: rightSide ? x : undefined, right: rightSide ? undefined : l.W - x, top: y - 26, opacity: prog(t, at, 0.4), fontFamily: F.head, fontWeight: 800, fontSize: l.tall ? 34 : 34, color: C.cream, whiteSpace: "nowrap", textAlign: rightSide ? "left" : "right" }}>{m.label}</div>
        );
      })}
      <div style={{ position: "absolute", left: cx - R * 0.7, width: R * 1.4, top: cy - (l.tall ? 85 : 75), textAlign: "center", opacity: 1 - endShown }}>
        <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 120 : 112, color: warn ? C.yellow : C.cream, lineHeight: 1, fontVariantNumeric: "tabular-nums" }}>{left}</div>
        <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: l.tall ? 34 : 30, color: C.muted, letterSpacing: 2, textTransform: "uppercase" }}>years left</div>
      </div>
      {p.endText && endShown > 0 && (
        <div style={{ position: "absolute", left: cx - R * 0.68, width: R * 1.36, top: cy, textAlign: "center", opacity: endShown, transform: `translateY(-50%) scale(${lerp(1.3, 1, endShown)})` }}>
          <div style={{ fontFamily: F.head, fontWeight: 900, fontSize: l.tall ? 60 : 48, color: C.red, lineHeight: 1.08 }}>{p.endText}</div>
        </div>
      )}
      {(p.start || p.caption) && (
        <div style={{ position: "absolute", left: l.x0, width: l.w, top: l.tall ? cy + R + 90 : cy + R + 66, textAlign: "center" }}>
          <Rise at={s.t0 + 0.5}>
            <Body tone={s.tone} size={l.tall ? 36 : 32} style={{ color: ink(s.tone), fontWeight: 700 }}>
              {p.caption ?? `Lease began ${p.start} · ends ${p.start + total}`}
            </Body>
          </Rise>
        </div>
      )}
      <Source s={s} />
    </AbsoluteFill>
  );
};

/* =====================================================================================
   CPF          props: kicker, salary (monthly pay, a number), prefix (default "S$"), own (% taken from pay, default 20),
                       employer (% the employer adds, default 17), ownCue (your share slides off the payslip into the
                       account), empCue (the employer's share drops in), totalCue (the total is stamped; stamp: false leaves it out), note, fast (Shorts)
   An example payslip: part of the pay slides off into a "CPF account" box before it is paid, the employer adds more,
   and the total share is stamped. Wide: payslip left, account right. Tall: payslip above, account below.
   ===================================================================================== */
const MONO_G = "'DejaVu Sans Mono', 'Courier New', monospace";
export const Cpf: Template = ({ s }) => {
  const l = useL();
  const { t, fps } = useT();
  const p = s.props;
  const pre: string = p.prefix ?? "S$";
  const salary: number = p.salary ?? 5000;
  const own: number = p.own ?? 20, emp: number = p.employer ?? 17;
  const ownAt = p.ownCue ? when(s, p.ownCue) : s.t0 + (p.fast ? 0.5 : 1.2);
  const empAt = p.empCue ? when(s, p.empCue) : ownAt + 1.4;
  const totAt = p.totalCue ? when(s, p.totalCue) : empAt + 1.2;
  const kOwn = prog(t, ownAt, 0.9, ease.inOut);
  const kEmp = prog(t, empAt, 0.9, ease.inOut);
  const ownAmt = (salary * own) / 100, empAmt = (salary * emp) / 100;
  const inBox = ownAmt * kOwn + empAmt * kEmp;
  const g = pop(t, fps, s.t0 + 0.05, { damping: 18 });
  const gb = pop(t, fps, s.t0 + 0.35, { damping: 18 });
  const tall = l.tall;
  const w = tall ? 860 : 820, fs = tall ? 40 : 38;
  const slipX = tall ? l.cx - w / 2 : l.x0 + 20, slipY = tall ? l.y0 + 80 : l.y0 + 70;
  const boxW = tall ? 700 : 560, boxH = tall ? 330 : 420;
  const boxX = tall ? l.cx - boxW / 2 : l.x0 + l.w - boxW - 20, boxY = tall ? slipY + 520 : slipY + 40;
  const row = (label: string, value: React.ReactNode, color: string = C.navy, op = 1) => (
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", padding: `${tall ? 20 : 18}px 0`, borderBottom: "2px dashed rgba(14,26,43,0.15)", opacity: op }}>
      <span style={{ fontFamily: F.body, fontWeight: 700, fontSize: fs, color: C.mutedDark }}>{label}</span>
      <span style={{ fontFamily: MONO_G, fontWeight: 700, fontSize: fs * 1.05, color }}>{value}</span>
    </div>
  );
  // the coin that travels from the payslip row to the box
  const chip = (k: number, text: string, color: string, fromY: number) => {
    if (k <= 0 || k >= 1) return null;
    const x0 = slipX + w - 120, y0 = fromY;
    const x1 = boxX + boxW / 2 - 90, y1 = boxY + boxH / 2;
    return (
      <div style={{ position: "absolute", left: lerp(x0, x1, k), top: lerp(y0, y1, k) - lerp(0, 80, Math.sin(k * Math.PI)), fontFamily: F.head, fontWeight: 900, fontSize: 44, color: C.navy, background: color, borderRadius: 40, padding: "8px 26px", boxShadow: "0 12px 30px rgba(0,0,0,0.4)" }}>{text}</div>
    );
  };
  const take = salary - ownAmt * kOwn;
  return (
    <AbsoluteFill>
      {p.kicker && (
        <div style={{ position: "absolute", left: l.x0, top: l.y0 - 40, width: l.w, textAlign: "center" }}>
          <Rise at={s.t0 + 0.2} from="down" dist={24}><Kicker>{p.kicker}</Kicker></Rise>
        </div>
      )}
      <div style={{ position: "absolute", left: slipX, top: slipY, width: w, transform: `scale(${g}) rotate(${lerp(-3, -1, g)}deg)`, background: "#FBF8F2", borderRadius: 22, padding: tall ? "38px 50px" : "34px 50px", boxShadow: "0 30px 70px rgba(0,0,0,0.45)" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 12 }}>
          <span style={{ fontFamily: F.head, fontWeight: 900, fontSize: tall ? 52 : 50, color: C.navy, letterSpacing: 4 }}>PAYSLIP</span>
          <span style={{ fontFamily: F.body, fontWeight: 700, fontSize: 26, color: C.mutedDark }}>Singapore · monthly</span>
        </div>
        {row("Salary", `${pre}${fmt(salary)}`)}
        {row(`Your CPF (${own}%)`, kOwn > 0 ? `-${pre}${fmt(ownAmt * kOwn)}` : `${pre}0`, kOwn > 0 ? C.red : C.navy)}
        {row("Paid to you", `${pre}${fmt(take)}`)}
        <div style={{ marginTop: 18, fontFamily: F.body, fontWeight: 700, fontSize: 26, color: C.mutedDark, opacity: prog(t, empAt, 0.4) }}>
          + your employer pays {emp}% ({pre}{fmt(empAmt)}) straight into your CPF
        </div>
      </div>
      <div style={{ position: "absolute", left: boxX, top: boxY, width: boxW, height: boxH, transform: `scale(${gb})`, background: "#13243A", border: `5px solid ${C.yellow}`, borderRadius: 26, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", boxShadow: "0 30px 70px rgba(0,0,0,0.45)" }}>
        <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: tall ? 36 : 32, color: C.muted, letterSpacing: 2, textTransform: "uppercase" }}>Your CPF account</div>
        <div style={{ fontFamily: MONO_G, fontWeight: 700, fontSize: tall ? 96 : 84, color: C.cream, marginTop: 12 }}>{pre}{fmt(inBox)}</div>
        <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: tall ? 30 : 26, color: C.muted, marginTop: 8 }}>every month</div>
        <div style={tall ? { position: "absolute", right: -60, top: -95 } : { position: "absolute", left: 0, right: 0, bottom: -100, display: "flex", justifyContent: "center" }}>
          {p.stamp !== false && <Stamp at={totAt} text={`${own + emp}%`} size={tall ? 110 : 104} color={C.yellow} rot={-8} small="OF PAY, SAVED" />}
        </div>
      </div>
      {chip(kOwn, `${own}%`, C.yellow, slipY + 200)}
      {chip(kEmp, `+${emp}%`, C.green, slipY + 340)}
      {p.note && (
        <div style={{ position: "absolute", left: l.x0, width: l.w, top: tall ? slipY - 70 : l.y1 + 10, textAlign: "center", opacity: prog(t, s.t0 + 0.8, 0.5) }}>
          <Body tone={s.tone} size={tall ? 28 : 26} style={{ color: sub(s.tone) }}>{p.note}</Body>
        </div>
      )}
      <Source s={s} />
    </AbsoluteFill>
  );
};
