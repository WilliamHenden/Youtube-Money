import React from "react";
import { AbsoluteFill, Audio, staticFile } from "remotion";
import { C, Tone } from "../lib/theme";
import { loadFonts } from "../lib/fonts";
import { prog, useT } from "../lib/anim";
import { SceneT, Timings, TimingsProvider } from "../lib/timings";
import { Background, Captions, ChannelBug, Grain, Wipe } from "../components/ui";
import { SceneCtx, Template, useL } from "./kit";
import { Answer, Bars, BigNumber, ChapterCard, Chart, Icons, Question, Split, Timeline, TitleCard } from "./templates-a";
import { EndCard, Flow, MapScene, NameWall, Photo, Quote, Subscribe } from "./templates-b";
import { Ident, Mark, Placeholder, Tank, Thumb } from "./templates-c";
import { Doc, Drill, Grid, Growth, ScaleMap } from "./templates-d";
import { DayCounter, DebtClock, DebtLine, Glitch, GroupGrid, Peg, Rates, Ratings } from "./templates-e";
import { Deadline, Nameplate, Owners, Payslip, Receipt, Stamps } from "./templates-f";
import { Cpf, LeaseClock } from "./templates-g";
import { BillScale, CapFlood, CapParts, CapSheet, CapSpin, NotProven, TvNumber, WorkDays } from "./templates-h";
import { F } from "../lib/theme";
import { ease, lerp } from "../lib/anim";

/** Every template a storyboard can name. To add one, write the component and list it here. */
export const TEMPLATES: Record<string, Template> = {
  title: TitleCard, chapter: ChapterCard, number: BigNumber, bars: Bars, chart: Chart, timeline: Timeline, map: MapScene,
  photo: Photo, split: Split, icons: Icons, question: Question, answer: Answer, quote: Quote, names: NameWall, flow: Flow,
  subscribe: Subscribe, end: EndCard, clip: Photo, ident: Ident, thumb: Thumb, tank: Tank, placeholder: Placeholder,
  grid: Grid, document: Doc, growth: Growth, scalemap: ScaleMap, drill: Drill,
  debtclock: DebtClock, ratings: Ratings, glitch: Glitch, debtline: DebtLine, peg: Peg, daycounter: DayCounter, groupgrid: GroupGrid, rates: Rates,
  payslip: Payslip, receipt: Receipt, stamps: Stamps, owners: Owners, deadline: Deadline, nameplate: Nameplate,
  leaseclock: LeaseClock, cpf: Cpf,
  tvnumber: TvNumber, capspin: CapSpin, capflood: CapFlood, capsheet: CapSheet, workdays: WorkDays, capparts: CapParts, billscale: BillScale, notproven: NotProven,
};
const FULL_BLEED = new Set(["photo", "clip", "map", "thumb", "placeholder", "scalemap", "drill", "document", "tvnumber", "capspin", "capflood", "capsheet"]);
const NO_BUG = new Set(["ident", "thumb"]); // these fill the frame, so the slow camera drift is left to them

const SceneView: React.FC<{ sc: SceneT; timings: Timings; opacity?: number }> = ({ sc, timings, opacity = 1 }) => {
  const { t } = useT();
  const l = useL();
  const Comp = TEMPLATES[sc.template ?? ""];
  if (!Comp) throw new Error(`Scene "${sc.id}" uses the template "${sc.template}", which doesn't exist. Templates: ${Object.keys(TEMPLATES).join(", ")}`);
  const tone: Tone = sc.tone ?? "navy";
  const props = { ...(sc.props ?? {}), ...(l.tall ? sc.props?.tall ?? {} : {}) };
  const ctx: SceneCtx = { id: sc.id, t0: sc.start, t1: sc.end, tone, props, cues: timings.cues, photos: timings.photos ?? {} };
  const drift = FULL_BLEED.has(sc.template!) ? 1 : 1 + 0.035 * ((t - sc.start) / (sc.end - sc.start));
  return (
    <AbsoluteFill style={{ opacity }}>
      <Background tone={tone} />
      <AbsoluteFill style={{ transform: `scale(${drift})`, transformOrigin: "50% 46%" }}>
        <Comp s={ctx} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/** A Short's opening line, huge, on a clean background of its own for the first seconds: the reason to stop scrolling.
    (Owner, 6 December 2026: over a dimmed scene it clashed with what was underneath.) */
const HookText: React.FC<{ hook: { text: string; accent?: string; until?: number } }> = ({ hook }) => {
  const { t } = useT();
  const until = hook.until ?? 2.6;
  const out = 1 - prog(t, until, 0.3);
  const words = hook.text.split(" ");
  return (
    <AbsoluteFill style={{ zIndex: 35, opacity: out, alignItems: "center", justifyContent: "center", background: `radial-gradient(ellipse at 50% 45%, ${C.navy2} 0%, ${C.navy} 70%)` }}>
      <div style={{ width: 960, textAlign: "center", fontFamily: F.head, fontWeight: 900, fontSize: 118, lineHeight: 1.02, letterSpacing: -3, textTransform: "uppercase" }}>
        {words.map((w, k) => {
          const at = 0.02 + k * 0.09;
          const g = Math.min(1, Math.max(0, (t - at) / 0.16));
          const hot = hook.accent && hook.accent.toUpperCase().split(" ").includes(w.toUpperCase().replace(/[^A-Z0-9$.%']/g, ""));
          return <span key={k} style={{ display: "inline-block", marginRight: 26, opacity: g, transform: `translateY(${(1 - g) * 40}px)`, color: hot ? C.yellow : C.white, textShadow: "0 8px 0 #0E1A2B, 0 14px 40px rgba(0,0,0,0.6)" }}>{w}</span>;
        })}
      </div>
    </AbsoluteFill>
  );
};

/** A small, silent Subscribe sign in the corner while the story carries on (31 December 2026): slides in, is pressed, slides out. */
const SubscribeSign: React.FC<{ at: number; dur: number }> = ({ at, dur }) => {
  const { t } = useT();
  if (t < at || t > at + dur) return null;
  const g = prog(t, at, 0.35) * (1 - prog(t, at + dur - 0.35, 0.35));
  const press = at + dur * 0.45;
  const pressed = t >= press;
  const dip = Math.sin(Math.min(1, Math.max(0, (t - press) / 0.3)) * Math.PI) * 0.07;
  return (
    <div style={{ position: "absolute", right: 56, top: 48, zIndex: 45, opacity: g, transform: `translateX(${(1 - g) * 60}px) scale(${1 - dip})`, transformOrigin: "100% 50%", display: "flex", alignItems: "center", gap: 16, background: pressed ? C.navy3 : C.red, borderRadius: 60, padding: "18px 40px", boxShadow: "0 12px 30px rgba(0,0,0,0.4)" }}>
      {pressed && <svg viewBox="0 0 24 24" width={44} height={44}><path d="M4 12.5 L9.5 18 L20 6.5" fill="none" stroke={C.green} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" /></svg>}
      <span style={{ fontFamily: F.head, fontWeight: 900, fontSize: 48, color: C.white, letterSpacing: -0.5 }}>{pressed ? "Subscribed" : "Subscribe"}</span>
    </div>
  );
};

/** Plays a whole video from timings.json alone: the scenes, their templates, captions and the mixed soundtrack. */
export const Storyboard: React.FC<{ timings: Timings }> = ({ timings }) => {
  loadFonts();
  const { t } = useT();
  const scenes = timings.scenes;
  const i = Math.max(0, scenes.findIndex((s) => t >= s.start && t < s.end));
  const cur = scenes[i] ?? scenes[scenes.length - 1];
  const prev = i > 0 ? scenes[i - 1] : undefined;
  const FADE = 0.55;
  const fading = cur.enter === "fade" && prev && t < cur.start + FADE;
  const fadeOut = timings.loop ? 0 : prog(t, timings.duration - 0.7, 0.6);
  const tone: Tone = cur.tone ?? "navy";
  const l = useL();
  // "bugIn": the channel mark starts large in the middle and travels to its corner as the scene opens
  const fly = cur.bugIn ? prog(t, cur.start + 0.55, 0.6, ease.inOut) : 1;
  const flying = !!cur.bugIn && fly < 1;
  return (
    <TimingsProvider value={timings}>
      <AbsoluteFill style={{ background: C.navy }}>
        {fading && <SceneView key={prev!.id} sc={prev!} timings={timings} />}
        <SceneView key={cur.id} sc={cur} timings={timings} opacity={fading ? prog(t, cur.start, FADE) : 1} />
        {scenes.slice(1).map((s, k) => (s.enter ?? "wipe") === "wipe" && <Wipe key={s.id} at={s.start} colors={k % 2 === 0 ? [C.red, C.yellow] : [C.blue, C.yellow]} />)}
        {timings.channel && !NO_BUG.has(cur.template ?? "") && !flying && <ChannelBug tone={tone} name={timings.channel} light={cur.template === "photo" || cur.template === "clip"} />}
        {flying && (
          <div style={{ position: "absolute", left: lerp(l.cx, l.tall ? l.cx - 150 : 80, fly), top: lerp(l.cy, l.tall ? 170 : 68, fly), transform: "translate(-50%,-50%)", zIndex: 30, opacity: prog(t, cur.start, 0.2) }}>
            <Mark size={lerp(l.tall ? 300 : 340, 40, fly)} />
          </div>
        )}
        {scenes.map((s) => s.subscribeSign && <SubscribeSign key={`sub-${s.id}`} at={(s.subscribeSign.cue ? timings.cues[s.subscribeSign.cue] : s.start) + (s.subscribeSign.after ?? 0)} dur={s.subscribeSign.dur ?? 4} />)}
        {cur.tag && (
          <div style={{ position: "absolute", right: l.tall ? undefined : 56, left: l.tall ? 0 : undefined, width: l.tall ? l.W : undefined, textAlign: "center", top: l.tall ? 210 : 40, zIndex: 45 }}>
            <span style={{ fontFamily: F.body, fontWeight: 800, fontSize: 30, color: C.navy, background: C.cream, border: `3px solid ${C.navy}`, borderRadius: 14, padding: "8px 20px" }}>{cur.tag}</span>
          </div>
        )}
        {timings.hook && t < (timings.hook.until ?? 2.6) + 0.4 && <HookText hook={timings.hook} />}
        <Captions />
        <Grain />
        <AbsoluteFill style={{ background: C.navy, opacity: fadeOut, zIndex: 60 }} />
        <Audio src={staticFile("audio.wav")} />
      </AbsoluteFill>
    </TimingsProvider>
  );
};
