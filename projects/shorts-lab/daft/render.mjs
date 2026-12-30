// node render.mjs rome|penny OUT.mp4|DIR [--stills 1.2,3.4] [--bg DIR] [--audio FILE] [--w 1080]
import { createRequire } from "module"; import { spawn } from "child_process"; import fs from "fs"; import path from "path"; import { fileURLToPath } from "url";
const { chromium } = createRequire("/")(process.env.PLAYWRIGHT || "playwright");
const here = path.dirname(fileURLToPath(import.meta.url)), a = process.argv.slice(2), opt = k => { const i = a.indexOf("--" + k); return i < 0 ? null : a[i + 1]; };
const [name, out] = a, tm = name.startsWith('hook_') ? { duration: 5 } : JSON.parse(fs.readFileSync(path.join(here, `../build/${name}/timings.json`))), FPS = 24, N = Math.round(tm.duration * FPS), bgDir = opt("bg");
const b = await chromium.launch({ args: ["--allow-file-access-from-files"] }), p = await b.newPage(); p.on("pageerror", e => { console.error(e); process.exit(1); });
await p.goto("file://" + here + "/page.html"); await p.evaluate(async tm => { window.TM = tm; await Promise.all(["60px Marker", "60px Hand", "900 60px Inter", "800 40px Inter"].map(f => document.fonts.load(f))); }, tm);
const frame = async f => { let bg = null; if (bgDir) { let k = f; while (k > 0 && !fs.existsSync(path.join(bgDir, `f${String(k).padStart(5, "0")}.jpg`))) k--; bg = "data:image/jpeg;base64," + fs.readFileSync(path.join(bgDir, `f${String(k).padStart(5, "0")}.jpg`)).toString("base64"); }
  const s = await p.evaluate(async ([name, t, bg]) => { T = t; let im; if (bg) { im = new Image(); im.src = bg; await im.decode(); } g.setTransform(1, 0, 0, 1, 0, 0); window[name](TM, im); return cv.toDataURL("image/jpeg", .92); }, [name, f / FPS, bg]); return Buffer.from(s.split(",")[1], "base64"); };
if (opt("stills")) { fs.mkdirSync(out, { recursive: true }); for (const t of opt("stills").split(",")) fs.writeFileSync(path.join(out, `s${String(Math.round(t * 100)).padStart(5, "0")}.jpg`), await frame(Math.min(N - 1, Math.round(t * FPS)))); }
else { const ff = spawn("ffmpeg", ["-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-", ...(opt("audio") ? ["-i", opt("audio")] : []), "-vf", `scale=${opt("w") || 1080}:-2`, "-c:v", "libx264", "-preset", "medium", "-crf", opt("crf") || "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });
  for (let f = 0; f < N; f++) if (!ff.stdin.write(await frame(f))) await new Promise(r => ff.stdin.once("drain", r)); ff.stdin.end(); await new Promise(r => ff.on("close", r)); }
await b.close();
