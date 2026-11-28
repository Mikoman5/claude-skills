# Video standard (explainers, trailers, product walk-throughs)

Read this before making any video longer than a few seconds. These rules came from a product trailer
that was rejected as "laggy and not attractive": it showed screenshots with a slow zoom, faded between
scenes, used a real-size cursor, ran at 30 fps and had no sound. Nothing in the screens moved. The
rules below are what replaced it. They draw on the channels that set the bar for explainers
(Kurzgesagt, Vox, CGP Grey, 3Blue1Brown, Fireship).

## The six rules

1. **Nothing waits.** Pause on any second: something meaningful is mid-move (a reveal landing, the
   camera travelling, the product doing what the voice says). Slow zooms, floating, pulsing and
   drifting to fill time are banned. They read as "the video is waiting". A scene with seconds to
   spare needs more story.
2. **The product behaves. No screenshots.** Rebuild the screen as live HTML from the real product
   (same names, labels and demo data) so cards file in, bars grow, counts tick, a card can be
   dragged. Look at the real, current screen first and match it side by side. Never invent a
   feature, and never show one that's switched off.
3. **A big cursor leads the eye, and its click causes the next thing.** About 100 px on a 1920
   frame (real size disappears). It enters from off-screen and leaves the frame, never fades in or
   out in place. The path is a human arc with a small overshoot, never robot-straight. The click
   squashes the cursor and the thing it causes starts on the same frame. After a click it steps aside.
4. **Cut while moving, in one direction. Never crossfade.** The film has one direction (say, left).
   The outgoing scene accelerates away, the cut lands mid-move, the incoming scene is already
   travelling and settles. Push in on both sides for "deeper into the same thought", rise for a
   conclusion. A direction change needs a visible cause.
5. **Colour changes only when the story turns.** Two or three grounds for the whole film, each a
   hard cut. One accent colour, on the thing being talked about. One left edge for every heading.
   Five text sizes, nothing under 28 px except text inside a rebuilt screen. One main thing per scene.
6. **Sound on every visible action**, plus a quiet music bed, for anything over 15 seconds. Effects
   are levelled to the same peak before mixing, and the page itself says when each one plays.

## Timing

- The voice is the clock. Get word timings (forced alignment from your text-to-speech provider) and
  land every reveal on the word that names it. Words on screen arrive as they are said.
- A list read fast ("Faster. Simpler. Free.") needs room. Lengthen the pauses in
  the reading itself (an SSML `<break time="0.3s" />`), never by cutting audio.
- One entrance is under 0.8 s. A group staggers within 0.5 s. Leave 0.3 to 0.75 s of stillness
  between an action and its result.
- Captions only where the picture is not already the words.

## Camera

- A move into the product frames the whole card being talked about: every column of a table, and
  especially the number the voice names. Fit the camera to the element, not a fixed zoom on a point,
  or the move cuts off the information it's meant to show.

## The voice must sound human

- Spell numbers out for the voice only ("$1,600" becomes "sixteen hundred dollars"). The screen keeps
  digits. Map the aligned words back to the written ones so timings hold.
- Read each line with its neighbours as context (most TTS APIs take previous and next text). Lines
  read one by one with no context sound like 40 separate robots.
- The music bed must be at least as long as the film. Regenerate it when the script grows.

## How it is built

- One HTML page, 1920 × 1080. Every element has one Web Animations timeline the length of the film;
  `scripts/render.cjs` steps it frame by frame
  (`RENDER_SIZE=1920x1080 RENDER_FPS=60 RENDER_CRF=16`).
- Small helpers worth writing once: per-property tracks (`to()`, `set()`), text that changes
  (`ticker()`), words on their moment (`say()`), cut while moving (`cut()`), a cursor with a human
  path and a click (`Cursor()`), and sound moments (`sfx()`).
- Video clips inside the page: `<video data-at="<ms on the film>" data-from="<s into the clip>">`.
  The renderer steps them like the animations. Use VP9 webm, because Playwright's Chromium has no
  H.264.
- Load the fonts before measuring anything, or cursor targets land a few pixels off.
- Check stills at the moments that matter (each cut, each click, mid-drag) before the full render.

## Thumbnails

- One face, one strong truthful emotion, one prop that is the question, then a 2–3 word headline in
  the free side, never over the face.
- Fix one element with an edit model rather than regenerating the whole image.
- Check it at 320 × 180 before showing it. Make two per video so YouTube's Test & compare can pick.

## Narration and names

- Never name a competitor or a customer company. No invented numbers. Demo-company names only.
- If the brand name is spelled in a way a voice will misread, write the spoken form for the voice
  and keep the written form on screen.
- Close on the viewer's own action and one ask, not a teaser for the next video.
