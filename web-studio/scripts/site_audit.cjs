// Read-only website audit: crawls same-site pages on phone and desktop and reports what's broken.
//
//   node site_audit.cjs <url> [--max-pages 20] [--out ./audit]
//
// Writes <out>/report.md, <out>/report.json and <out>/shots/. Only ever makes GET navigations and
// never clicks or submits. Analytics and ad tags are blocked so the crawl can't pollute GA4 or Ads.
const fs = require("fs");
const path = require("path");

// Needs Playwright: `npm i playwright && npx playwright install chromium`, or point PLAYWRIGHT_PATH
// at an existing install (e.g. some-project/node_modules/playwright).
const { chromium } = require(process.env.PLAYWRIGHT_PATH || "playwright");

const VIEWPORTS = [
  { name: "phone", width: 390, height: 844, isMobile: true, hasTouch: true },
  { name: "desktop", width: 1440, height: 900, isMobile: false, hasTouch: false },
];
const BLOCKED = /google-analytics\.com|googletagmanager\.com|googleadservices\.com|doubleclick\.net|google\.[a-z.]+\/(pagead|ads)|connect\.facebook\.net|facebook\.com\/tr|clarity\.ms|hotjar\.com/i;
const SKIP_LINK = /\.(pdf|zip|jpe?g|png|webp|avif|gif|svg|mp4|webm|xml|txt)(\?|$)/i;
// These answer robots with errors whether or not the page exists, so they get checked by hand.
const REFUSES_ROBOTS = /(^|\.)(facebook|instagram|linkedin|twitter|x|tiktok)\.com$/i;
const MAX_SHOTS = 8;

function parseArgs(argv) {
  const opts = { url: null, maxPages: 20, out: "./audit" };
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === "--max-pages") opts.maxPages = Number(argv[++i]);
    else if (argv[i] === "--out") opts.out = argv[++i];
    else if (!opts.url) opts.url = argv[i];
  }
  if (!opts.url) {
    console.error("Usage: node site_audit.cjs <url> [--max-pages 20] [--out ./audit]");
    process.exit(2);
  }
  return opts;
}

const sameSite = (a, b) => a.replace(/^www\./, "") === b.replace(/^www\./, "");
const normalize = (u) => { const x = new URL(u); x.hash = ""; return x.href; };
const slug = (u) => (new URL(u).pathname.replace(/[^a-z0-9]+/gi, "-").replace(/^-|-$/g, "") || "home").slice(0, 80);

// Scrolls the whole page so lazy images load, shooting up to MAX_SHOTS viewports on the way down.
// Full-page screenshots leave lazy images blank, and "instant" beats any smooth-scroll CSS.
async function scrollAndShoot(page, shotPath) {
  const { height, vh } = await page.evaluate(() => ({ height: document.documentElement.scrollHeight, vh: window.innerHeight }));
  const step = Math.max(300, Math.round(vh * 0.8));
  const stops = Math.max(1, Math.ceil((height - vh) / step) + 1);
  const shotEvery = Math.ceil(stops / MAX_SHOTS);
  for (let i = 0; i < stops; i++) {
    await page.evaluate((top) => window.scrollTo({ top, behavior: "instant" }), i * step);
    await page.waitForTimeout(150);
    if (i % shotEvery === 0) {
      await page.waitForTimeout(450);
      await page.screenshot({ path: shotPath(String(i).padStart(2, "0")) });
    }
  }
  await page.evaluate(() => window.scrollTo({ top: 0, behavior: "instant" }));
}

function inspectPage(page) {
  return page.evaluate(() => {
    const visible = (el) => {
      const r = el.getBoundingClientRect();
      const s = getComputedStyle(el);
      return r.width > 0 && r.height > 0 && s.visibility !== "hidden" && s.display !== "none";
    };
    const describe = (el) => {
      const text = (el.innerText || el.getAttribute("aria-label") || "").trim().slice(0, 40);
      return `<${el.tagName.toLowerCase()}> ${text}`.trim();
    };
    const doc = document.documentElement;
    // clientWidth, because on phones innerWidth grows to fit overflowing content and hides it.
    const layoutWidth = doc.clientWidth;
    const overflowers = doc.scrollWidth > layoutWidth + 1
      ? [...document.body.querySelectorAll("*")]
          .filter((el) => visible(el) && el.getBoundingClientRect().right > layoutWidth + 1)
          .slice(0, 5).map(describe)
      : [];
    const imgs = [...document.images];
    return {
      title: document.title.trim(),
      description: document.querySelector('meta[name="description"]')?.content?.trim() || "",
      lang: doc.lang || "",
      hasViewportMeta: !!document.querySelector('meta[name="viewport"]'),
      h1s: [...document.querySelectorAll("h1")].filter(visible).length,
      overflowPx: Math.max(0, doc.scrollWidth - layoutWidth),
      overflowers,
      brokenImages: imgs.filter((i) => i.currentSrc && i.complete && i.naturalWidth === 0).map((i) => i.currentSrc),
      missingAlt: imgs.filter((i) => !i.hasAttribute("alt") && visible(i)).map((i) => i.currentSrc || i.src).slice(0, 10),
      smallTargets: [...document.querySelectorAll("a[href], button, [role=button], input:not([type=hidden]), select")]
        .filter((el) => { if (!visible(el)) return false; const r = el.getBoundingClientRect(); return r.width < 32 || r.height < 32; })
        .slice(0, 8).map(describe),
      unlabeled: [...document.querySelectorAll("input:not([type=hidden]):not([type=submit]):not([type=button]), select, textarea")]
        .filter((el) => visible(el) && !el.labels?.length && !el.getAttribute("aria-label") && !el.getAttribute("aria-labelledby"))
        .map((el) => el.name || el.id || el.type).slice(0, 8),
      deadLinks: [...document.querySelectorAll('a[href="#"], a[href=""], a:not([href])')]
        .filter((a) => visible(a) && !a.getAttribute("role") && !a.onclick).map(describe).slice(0, 8),
      links: [...document.querySelectorAll("a[href]")].map((a) => a.href),
    };
  });
}

async function run() {
  const opts = parseArgs(process.argv.slice(2));
  const start = normalize(opts.url);
  const host = new URL(start).hostname;
  const shots = path.join(opts.out, "shots");
  fs.mkdirSync(shots, { recursive: true });

  const browser = await chromium.launch();
  const queue = [start];
  const seen = new Set(queue);
  const pages = [];
  const allLinks = new Map();

  for (let i = 0; i < queue.length && pages.length < opts.maxPages; i++) {
    const url = queue[i];
    const result = { url, findings: [] };
    for (const vp of VIEWPORTS) {
      const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, isMobile: vp.isMobile, hasTouch: vp.hasTouch });
      await ctx.route(BLOCKED, (route) => route.abort());
      const page = await ctx.newPage();
      const add = (severity, what) => result.findings.push({ severity, viewport: vp.name, what });
      const errors = new Set();
      const failed = new Set();
      page.on("pageerror", (e) => errors.add(e.message.split("\n")[0]));
      page.on("console", (m) => { if (m.type() === "error" && !/ERR_FAILED|Failed to load resource/.test(m.text())) errors.add(m.text().slice(0, 200)); });
      page.on("response", (r) => { if (r.status() >= 400) failed.add(`${r.status()} ${r.url()}`); });
      page.on("requestfailed", (r) => {
        const why = r.failure()?.errorText || "";
        if (!BLOCKED.test(r.url()) && !/ERR_ABORTED/.test(why)) failed.add(`${why} ${r.url()}`);
      });

      let status = 0;
      let loadMs = 0;
      try {
        const t0 = Date.now();
        const res = await page.goto(url, { waitUntil: "load", timeout: 45000 });
        loadMs = Date.now() - t0;
        status = res ? res.status() : 0;
      } catch (e) {
        add("critical", `Page did not load: ${e.message.split("\n")[0]}`);
        await ctx.close();
        continue;
      }
      if (status >= 400) add("critical", `Page returned HTTP ${status}`);

      await scrollAndShoot(page, (n) => path.join(shots, `${slug(url)}-${vp.name}-${n}.png`));
      const info = await inspectPage(page);

      result.title = info.title;
      result.loadMs = { ...(result.loadMs || {}), [vp.name]: loadMs };
      errors.forEach((e) => add("high", `JavaScript error: ${e}`));
      failed.forEach((f) => add("high", `Failed request: ${f}`));
      info.brokenImages.forEach((s) => add("high", `Broken image: ${s}`));
      if (vp.isMobile && !info.hasViewportMeta) add("high", "No viewport meta tag, so phones show a shrunken desktop page");
      if (info.overflowPx > 0) add("high", `Page scrolls sideways by ${info.overflowPx}px. Widest: ${info.overflowers.join(" | ") || "unknown"}`);
      if (loadMs > 6000) add("medium", `Slow load: ${(loadMs / 1000).toFixed(1)}s to the load event`);
      if (info.deadLinks.length) add("medium", `Links going nowhere: ${info.deadLinks.join(" | ")}`);
      if (info.unlabeled.length) add("medium", `Form fields with no label: ${info.unlabeled.join(", ")}`);
      if (vp.isMobile && info.smallTargets.length) add("low", `Tap targets under 32px: ${info.smallTargets.join(" | ")}`);
      if (info.missingAlt.length) add("low", `${info.missingAlt.length}+ images with no alt attribute, e.g. ${info.missingAlt[0]}`);
      if (vp.name === "desktop") {
        if (!info.title) add("medium", "No page title");
        if (!info.description) add("medium", "No meta description");
        if (info.h1s !== 1) add("medium", `${info.h1s} visible H1 headings (should be 1)`);
        if (!info.lang) add("medium", "No lang attribute on <html>");
      }
      for (const link of info.links) {
        let parsed;
        try { parsed = new URL(link); } catch { continue; }
        if (!/^https?:$/.test(parsed.protocol)) continue;
        const clean = normalize(link);
        if (!allLinks.has(clean)) allLinks.set(clean, url);
        if (sameSite(parsed.hostname, host) && !SKIP_LINK.test(parsed.pathname) && !seen.has(clean)) {
          seen.add(clean);
          queue.push(clean);
        }
      }
      await ctx.close();
    }
    pages.push(result);
    console.log(`${pages.length}. ${url}: ${result.findings.length} findings`);
  }

  // Check every link found on the crawled pages, including ones past the page limit.
  const brokenLinks = [];
  const request = await browser.newContext();
  const socialLinks = [...allLinks.keys()].filter((l) => REFUSES_ROBOTS.test(new URL(l).hostname));
  const links = [...allLinks.entries()].filter(([l]) => !REFUSES_ROBOTS.test(new URL(l).hostname));
  for (let i = 0; i < links.length; i += 8) {
    await Promise.all(links.slice(i, i + 8).map(async ([link, from]) => {
      try {
        const res = await request.request.get(link, { timeout: 20000, maxRedirects: 5 });
        // 401, 403, 405 and 429 usually mean a site refusing robots, not a broken link.
        if (res.status() >= 400 && ![401, 403, 405, 429, 999].includes(res.status())) brokenLinks.push({ link, from, status: res.status() });
      } catch (e) {
        brokenLinks.push({ link, from, status: e.message.split("\n")[0].slice(0, 80) });
      }
    }));
  }
  await browser.close();

  const report = { start, audited: new Date().toISOString(), pagesFound: seen.size, pages, brokenLinks, socialLinks };
  fs.writeFileSync(path.join(opts.out, "report.json"), JSON.stringify(report, null, 2));

  const order = ["critical", "high", "medium", "low"];
  const counts = Object.fromEntries(order.map((s) => [s, 0]));
  pages.forEach((p) => p.findings.forEach((f) => counts[f.severity]++));
  counts.high += brokenLinks.length;

  const md = [
    `# Site audit: ${start}`, "",
    `Pages audited: ${pages.length} of ${seen.size} found. Links checked: ${links.length}.`,
    `Critical ${counts.critical} · High ${counts.high} · Medium ${counts.medium} · Low ${counts.low}`, "",
    "Measured checks only. Look at the screenshots in shots/ and confirm a finding before reporting it.", "",
  ];
  if (brokenLinks.length) {
    md.push("## Broken links", "");
    brokenLinks.forEach((b) => md.push(`- **${b.status}** ${b.link} (found on ${b.from})`));
    md.push("");
  }
  if (socialLinks.length) {
    md.push("## Social links to check by hand", "");
    socialLinks.forEach((l) => md.push(`- ${l}`));
    md.push("");
  }
  for (const p of pages) {
    if (!p.findings.length) continue;
    md.push(`## ${p.url}`, "");
    [...p.findings]
      .sort((a, b) => order.indexOf(a.severity) - order.indexOf(b.severity))
      .forEach((f) => md.push(`- **${f.severity}** (${f.viewport}) ${f.what}`));
    md.push("");
  }
  fs.writeFileSync(path.join(opts.out, "report.md"), md.join("\n"));
  console.log(`\nCritical ${counts.critical}, High ${counts.high}, Medium ${counts.medium}, Low ${counts.low}`);
  console.log(`Report: ${path.join(opts.out, "report.md")}`);
}

run().catch((e) => { console.error(e); process.exit(1); });
