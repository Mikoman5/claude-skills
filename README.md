# Claude skills

Skills for [Claude](https://claude.ai) and [Claude Code](https://claude.com/claude-code). Nine
help with everyday life, for anyone; two come from building and marketing a real SaaS product and
the small-business websites around it, and are in regular use on live sites.

## For everyday life

| Skill | What it does |
|---|---|
| [`scam-check`](scam-check/) | Paste or screenshot a text, email, call, ad, listing or job offer and ask "is this a scam?". You get a calm verdict, the warning signs it found, what to do now, and where to report it. If you already clicked or paid, it goes straight to limiting the damage. |
| [`paperwork-helper`](paperwork-helper/) | Explains an official letter in plain words (what it is, **the deadline**, how serious it is, your options), then writes the letter to push back: a billing dispute, an insurance appeal, a fine, a complaint, flight compensation, or a formal demand letter. It also knows who to go to next if the company says no. |
| [`subscription-checker`](subscription-checker/) | Finds every subscription and repeat charge in a bank or card statement, spots price increases and double charges, adds up the yearly cost, then gives the messages and call scripts to cancel or negotiate. A small script reads CSV exports from almost any bank. |
| [`conversation-practice`](conversation-practice/) | Rehearse a hard conversation before you have it: asking for a raise, a landlord, family, saying no to a client. Claude plays the other person realistically (works well in voice mode), then tells you what worked and gives you three lines to remember. |
| [`meal-planner`](meal-planner/) | Send a photo of your fridge and get a week of meals for your household, budget and weeknight time, using up what you have first, plus one grocery list sorted by store aisle. |
| [`purchase-advisor`](purchase-advisor/) | For a car, appliance, mattress, TV, laptop or phone plan: the real cost per year, the fake-review and extended-warranty traps, your consumer rights, and a shortlist of three. |

| [`job-search`](job-search/) | Tailors your CV and cover letter to a job posting (never inventing experience), preps you for the interview with likely questions and your own stories, runs a mock interview, and writes the follow-ups. Also flags job scams. |
| [`homework-helper`](homework-helper/) | For parents: photograph the homework and learn how the school teaches it now, in plain words, with questions and hints to guide your child without giving the answer. Knows the common methods in the US, UK and Quebec. |
| [`moving-helper`](moving-helper/) | A checklist timed back from your moving day, everyone who needs your new address, mover red flags, and lease rules, including Quebec's July 1 and the 2024 lease changes. |

All of them answer in your language (English or French, and others), never log into your
accounts, and never send or pay anything for you. They are not legal, financial or medical advice, and
they say when you need a real person.

**Use them in the Claude app:** zip the skill's folder so the folder itself is inside the zip
(`scam-check.zip` → `scam-check/SKILL.md`), then go to Customize → Skills → **+** → Create skill →
Upload a skill. Code execution must be on (Settings → Capabilities). Menus move, so if these
names have changed, search Claude's help centre for "use skills". In Claude Code, put the folder
in `~/.claude/skills/`.

## For building and marketing websites

Each one is a folder you drop into `~/.claude/skills/` (every project) or a project's
`.claude/skills/` (that project only).

| Skill | What it does |
|---|---|
| [`web-studio`](web-studio/) | A creative director and front-end engineer in one. Designs, builds, animates and repairs websites, makes the images and video that go with them, and audits any site for broken parts with a read-only crawler. Built around a screenshot review loop, so it looks at the result instead of trusting the code. |
| [`google-growth-review`](google-growth-review/) | A recurring Google Ads + GA4 + Search Console + local SEO review for a local service business. It saves each run, diffs it against the last one, checks whether last run's advice was done and whether it worked, and writes a short, ranked plan. Read-only. |

## web-studio

Ask for things like *"audit example.com"*, *"this landing page looks generic, make it better"*,
*"add motion to the hero"* or *"make a 15-second vertical promo of the pricing card"*.

- **`SKILL.md`**: picks the job (audit, design and build, media), then runs the review loop:
  render at phone and desktop sizes, critique the screenshots, fix the worst thing, repeat.
- **`references/craft.md`**: the design standard. What makes a page look AI-made, layout, type,
  colour, motion timings, performance targets, accessibility and SEO.
- **`references/tools.md`**: which tool for which job, and spending rules for paid AI generation.
- **`references/video.md`**: six rules for product videos that don't look like a slideshow.
- **`scripts/site_audit.cjs`**: a read-only crawler. Checks phone and desktop for JS errors, failed
  requests, broken images and links, sideways scroll, small tap targets, and missing titles,
  descriptions, H1s, `lang` and alt text. Blocks analytics and ad tags so it never skews your numbers.
- **`scripts/render.cjs`**: renders an animated HTML page to an exact-frame MP4, so motion
  graphics with real text and UI cost nothing.

```bash
npm i playwright && npx playwright install chromium
node web-studio/scripts/site_audit.cjs https://example.com --max-pages 20 --out ./audit
node web-studio/scripts/render.cjs card.html out.mp4 10        # needs ffmpeg on PATH
```

Required: Node 18+, Playwright, ffmpeg (for video). Optional, used only if connected: Canva MCP,
the Higgsfield CLI, and Google's GA4 and Ads MCP servers for evidence.

## google-growth-review

Ask *"are the Google ads working?"*, *"Google review"* or *"why no leads from Google?"*.

- **`SKILL.md`**: load last run → pull data → snapshot → compare → grade last run's
  recommendations (done / verified / no effect) → diagnose → report.
- **`references/playbook.md`**: how an expert reads a small local account. The three shelves of a
  local search (ads, map pack, organic), the diagnosis order, the conversion setup, negative keyword
  classes, when Smart Bidding is premature, local SEO, and sample-size rules that stop it calling
  noise a trend.
- **`references/queries.md`**: the same GAQL, GA4 and Search Console pulls every run, so runs compare.
- **`references/profile_template.md`**: the one file you fill in about the business (service area,
  account ids, lead channels). The first run helps you fill it in.
- **`scripts/compare.py`**: diffs two snapshots into a markdown table. Standard library only.
- **`scripts/gsc.py`**: a read-only Search Console pull, including tracked keyword positions.

Required:
- Google's official MCP servers: [google-ads-mcp](https://github.com/googleads/google-ads-mcp) and
  [google-analytics-mcp](https://github.com/googleanalytics/google-analytics-mcp).
- For Search Console: Python 3.9+, `pip install google-auth requests`, and Application Default
  Credentials with the `webmasters.readonly` scope.

It writes to `growth/` in your project: your profile, decisions and run history. **That folder
holds account ids and real business numbers, so keep it out of any public repo.**

## subscription-checker script

```bash
python subscription-checker/scripts/find_recurring.py statement.csv [more.csv ...] [--json]
```

Python 3.9+, standard library only. It works out the columns itself: with or without a header
row, one signed amount or separate debit and credit columns, `12.99` or `12,99`, day/month or
month/day dates, comma or semicolon separated.

## Safety

The two website skills are read-only by default. They never deploy, publish, spend, change an ad account or
submit a form on a live site without an explicit yes. Neither invents reviews, numbers or customers.

## License

MIT. See [LICENSE](LICENSE).
