# Tools: what to use and what it costs

Check that a tool works when you need it. If one is down or not installed, say so and offer the
next-best route, rather than quietly delivering less. Only Playwright and ffmpeg are required; the
rest are optional and used only if connected.

## Spending rules

Credits and AI limits are real money and they run out, so:

- Before any paid generation job, check the balance and price the job with the tool's own cost
  command if it has one (Higgsfield: `higgsfield account status`, then
  `higgsfield generate cost <model> ...` with the same params).
- If a job costs more than the credits left, or more than a small threshold the user sets (default
  about 5 credits), tell the user the price and the free alternative, and wait for their answer.
- Draft cheaply and check before going to high resolution. No variations unless asked. Run jobs one
  or two at a time, because several in parallel sometimes come back empty.
- Follow each connector's own consent rules. Some (Canva video, for example) require a specific
  warning and an explicit yes before a job that can use up a monthly limit.

## Which tool for which job

| Job | First choice | Why, or the alternative |
|---|---|---|
| Layout directions, mockups | A clickable HTML mockup or a design canvas, if one is available | Shareable, on the design system |
| Real website | Code in the actual project | A hosted site builder only when the user asks for one |
| Motion with exact words, UI, logos | HTML/CSS rendered to MP4 with `scripts/render.cjs` (free) | Pixel-exact and editable, so it's the default |
| Photo-style image | An image model (Higgsfield, Canva `generate-image`, or similar) | Placeholder only; see the AI-image rule in `SKILL.md` |
| Consistent character | Image model with reference images | Keep a character sheet with the reference ids |
| Social graphic, flyer, poster, deck | Canva | Editable afterwards by the user |
| On-brand Canva design | Canva `generate-design` with `brand_kit_id` | `list-brand-kits` first, and ask which kit |
| Resize to other formats | Canva `resize-design` | |
| Remove a background | Canva `remove-background` | Or a video background remover for clips |
| Cinematic footage nothing else can fake | A video model (Seedance, Veo, Kling) | Expensive, so always priced first |
| Music and sound effects | An audio model | Cheap, but still price it |
| Upscale or fix footage | Upscale, frame-rate and deflicker models | Price first |
| Cut, join, caption, mix, compress | ffmpeg (free) | Below |
| Design critique, accessibility, copy | A design-critique, accessibility or UX-copy skill if installed | Or a fresh subagent given only screenshots |
| Look at a page | Playwright | A real signed-in browser session when a login is needed |

Higgsfield is a command-line tool plus skills, not an MCP connector, so it never appears in the
connection list. Check it with `higgsfield account status`.

## Video the free way

For Reels, hero loops and product motion, build the frames in HTML/CSS and render them:

```
node "<this skill>/scripts/render.cjs" <card.html> <out.mp4> <seconds>
```

- It freezes every CSS animation and Web Animation, steps them frame by frame, and pipes the frames
  to ffmpeg, so every frame is exact. Use CSS animations with delays (`animation: name dur delay both`).
- Size defaults to 1080 × 1920 (vertical). `RENDER_SIZE=1920x1080` for landscape, `RENDER_FPS=60`
  for smooth UI motion, `RENDER_CRF=16` for higher quality.
- Check three or four frames before calling it done: `ffmpeg -ss <t> -i out.mp4 -frames:v 1 f.png`.

## ffmpeg recipes

```
# Trim without re-encoding
ffmpeg -ss 00:00:03 -to 00:00:11 -i in.mp4 -c copy out.mp4

# Website hero loop: no audio, small, starts fast
ffmpeg -i in.mp4 -an -vf "scale=1280:-2,fps=30" -c:v libx264 -crf 28 -preset slow -pix_fmt yuv420p -movflags +faststart hero.mp4

# Vertical crop from landscape
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy vertical.mp4

# Burn in captions
ffmpeg -i in.mp4 -vf "subtitles=captions.srt" -c:a copy captioned.mp4

# Web-ready upload copy with normalised audio
ffmpeg -i in.mp4 -c:v libx264 -crf 24 -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5" -c:a aac -b:a 192k -movflags +faststart out.mp4
```

## Evidence (read-only, optional)

Use these to decide what to design. They describe one business, so never use one site's numbers for
another brand's claims. Ad changes are made by the user in Google's own interface.

- **GA4:** Google's Analytics MCP server. Funnels with `run_funnel_report`, sources with `run_report`.
- **Google Ads:** Google's Ads MCP server, `search` with GAQL. Landing page and search term
  performance.
- Keep the property and account ids in the project's own notes, not in this skill.

## Network quirks

- Antivirus or corporate TLS inspection can break HTTPS from scripts. Point the tool at the
  inspection root certificate (`NODE_EXTRA_CA_CERTS`, `REQUESTS_CA_BUNDLE`) rather than turning
  verification off.
- If big curl uploads stall, add `-H "Expect:"`, or re-encode the file smaller.
