// Makes the channel's YouTube branding at YouTube's sizes: profile picture, banner, watermark.
//   node design/channel/make_branding.cjs        -> design/channel/*.png
// Style: the channel's navy and yellow, Montserrat, and the yellow "$" mark used in every video.
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");

const ROOT = path.resolve(__dirname, "../..");
const FONTS = path.join(ROOT, "pipeline/video/node_modules/@fontsource");
const font = (f) => "data:font/woff2;base64," + fs.readFileSync(f).toString("base64");
const NAME = "MONEY STORIES FOREVER";
const TAG = "True stories of how money really works";
const C = { navy: "#0E1A2B", navy2: "#15243A", navy3: "#22385A", cream: "#F4EFE6", yellow: "#F5B83D", red: "#E3463B", muted: "#8FA0B8" };

const css = `
@font-face { font-family: M; font-weight: 900; src: url(${font(path.join(FONTS, "montserrat/files/montserrat-latin-900-normal.woff2"))}); }
@font-face { font-family: M; font-weight: 800; src: url(${font(path.join(FONTS, "montserrat/files/montserrat-latin-800-normal.woff2"))}); }
@font-face { font-family: I; font-weight: 600; src: url(${font(path.join(FONTS, "inter/files/inter-latin-600-normal.woff2"))}); }
* { margin: 0; box-sizing: border-box; }
html, body { width: 100%; height: 100%; }
.mark { background: ${C.yellow}; color: ${C.navy}; font: 900 1px M; display: flex; align-items: center; justify-content: center; }
`;
const rays = (cx, cy, size, opacity) => {
  const n = 16, out = [];
  for (let i = 0; i < n; i++) out.push(`<div style="position:absolute;left:${cx}px;top:${cy}px;width:${size}px;height:${size * 0.075}px;transform-origin:0 50%;transform:translateY(-50%) rotate(${(360 / n) * i}deg);background:linear-gradient(90deg, rgba(245,184,61,${opacity}), rgba(245,184,61,0));clip-path:polygon(0 50%,100% 0,100% 100%)"></div>`);
  return out.join("");
};

const pages = {
  // 800 x 800, shown as a circle as small as 24 px: the mark alone, filling the circle.
  "profile-800.png": { w: 800, h: 800, transparent: false, html: `
    <div class="mark" style="width:800px;height:800px;font-size:560px;letter-spacing:-10px;padding-bottom:20px">$</div>` },

  // 150 x 150 watermark, shown over the video as a subscribe button: the mark on a transparent background.
  "watermark-150.png": { w: 150, h: 150, transparent: true, html: `
    <div class="mark" style="width:150px;height:150px;border-radius:40px;font-size:100px;padding-bottom:4px">$</div>` },

  // 2560 x 1440 banner. Only the middle 1546 x 423 shows on every device, so everything that matters sits there.
  "banner-2560x1440.png": { w: 2560, h: 1440, transparent: false, html: `
    <div style="position:relative;width:2560px;height:1440px;overflow:hidden;background:radial-gradient(1400px 900px at 50% 50%, ${C.navy3} 0%, ${C.navy2} 38%, ${C.navy} 75%)">
      ${rays(1280, 720, 1500, 0.10)}
      <div style="position:absolute;inset:0;background-image:radial-gradient(rgba(244,239,230,0.05) 2px, transparent 2px);background-size:46px 46px"></div>
      <div style="position:absolute;left:507px;top:508px;width:1546px;height:423px;display:flex;align-items:center;justify-content:center;gap:56px">
        <div class="mark" style="flex:none;width:250px;height:250px;border-radius:68px;font-size:170px;padding-bottom:8px;box-shadow:0 22px 50px rgba(0,0,0,0.45)">$</div>
        <div style="display:flex;flex-direction:column;gap:22px">
          <div style="font:900 96px/1 M;letter-spacing:9px;color:${C.cream};white-space:nowrap">MONEY STORIES<br>FOREVER</div>
          <div style="width:300px;height:12px;border-radius:6px;background:${C.red}"></div>
          <div style="font:600 44px/1.2 I;color:${C.muted};letter-spacing:1px">${TAG}</div>
        </div>
      </div>
    </div>` },
};

(async () => {
  const browser = await chromium.launch();
  for (const [file, p] of Object.entries(pages)) {
    const page = await browser.newPage({ viewport: { width: p.w, height: p.h }, deviceScaleFactor: 1 });
    await page.setContent(`<html><head><style>${css}</style></head><body style="background:${p.transparent ? "transparent" : C.navy}">${p.html}</body></html>`);
    await page.evaluate(() => document.fonts.ready);
    const out = path.join(__dirname, file);
    await page.screenshot({ path: out, omitBackground: p.transparent });
    console.log("wrote", path.relative(ROOT, out));
    await page.close();
  }
  await browser.close();
})();
