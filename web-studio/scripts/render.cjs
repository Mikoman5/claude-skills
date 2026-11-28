// Render an animated HTML page to a social- or YouTube-ready MP4 (H.264).
//
//   node render.cjs <card.html> <out.mp4> [seconds=10]
//
// The page's CSS animations and Web Animations are frozen and stepped frame by frame, so every frame
// is exact: no dropped frames, no timing jitter. Images are relative to the HTML file.
//
// Needs Playwright (`npm i playwright && npx playwright install chromium`, or PLAYWRIGHT_PATH) and
// ffmpeg on PATH (or FFMPEG=/path/to/ffmpeg).
//
// Env:  RENDER_SIZE=1080x1920 (default, vertical) or 1920x1080   RENDER_FPS=30   RENDER_CRF=24
//       FONTS_DIR=/path/to/fonts  replaces every "FONTS/" in the HTML with that folder.
const fs = require("fs");
const path = require("path");
const { spawn } = require("child_process");

const { chromium } = require(process.env.PLAYWRIGHT_PATH || "playwright");
const FPS = Number(process.env.RENDER_FPS || 30);
const [W, H] = (process.env.RENDER_SIZE || "1080x1920").split("x").map(Number);
const FFMPEG = process.env.FFMPEG || "ffmpeg";

(async () => {
  const [src, out, secs = "10"] = process.argv.slice(2);
  if (!src || !out) {
    console.error("Usage: node render.cjs <card.html> <out.mp4> [seconds=10]");
    process.exit(2);
  }
  const seconds = Number(secs);
  let html = fs.readFileSync(src, "utf8");
  if (process.env.FONTS_DIR) {
    const fonts = path.resolve(process.env.FONTS_DIR).replace(/\\/g, "/");
    html = html.replaceAll("FONTS/", `file:///${fonts}/`);
  }
  const built = src.replace(/\.html$/, ".built.html");
  fs.writeFileSync(built, html);

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await page.goto("file:///" + path.resolve(built).replace(/\\/g, "/"));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  await page.evaluate(() => document.getAnimations().forEach((a) => a.pause()));

  const ff = spawn(FFMPEG, ["-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg",
    "-i", "-", "-vf", "scale=in_range=full:out_range=tv,format=yuv420p", "-color_range", "tv", "-c:v", "libx264",
    "-profile:v", "high", "-preset", "slow", "-crf", process.env.RENDER_CRF || "24",
    "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });

  const frames = Math.round(seconds * FPS);
  for (let i = 0; i < frames; i++) {
    const t = (i * 1000) / FPS;
    await page.evaluate(async (ms) => {
      document.getAnimations().forEach((a) => { a.currentTime = ms; });
      // <video data-at="ms on the film" data-from="s into the clip" data-rate="1">: stepped like the animations (VP9 webm)
      await Promise.all([...document.querySelectorAll("video[data-at]")].map((v) => {
        const s = Math.min(Math.max(0, (ms - +v.dataset.at) / 1000) * +(v.dataset.rate || 1) + +(v.dataset.from || 0), (v.duration || 1e9) - 0.02);
        if (Math.abs(v.currentTime - s) < 1e-3) return null;
        return new Promise((r) => { v.addEventListener("seeked", r, { once: true }); v.currentTime = s; });
      }));
    }, t);
    const buf = await page.screenshot({ type: "jpeg", quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
    if (i % FPS === 0) process.stdout.write(`${i / FPS}s `);
  }
  ff.stdin.end();
  await new Promise((r, j) => ff.on("close", (c) => (c === 0 ? r() : j(new Error("ffmpeg exit " + c)))));
  await browser.close();
  fs.unlinkSync(built);
  console.log(`\n${out} ${(fs.statSync(out).size / 1024 / 1024).toFixed(1)} MB, ${seconds}s`);
})().catch((e) => { console.error(e); process.exit(1); });
