# Craft standard

## The idea comes first

Every page needs one idea you could describe to someone over the phone: a metro line of the
neighbourhoods served, a room-by-room checklist, a before/after drag slider. If the idea is "clean and modern", there is
no idea yet. Find it in what's true about this business that a competitor couldn't claim.

## What makes a page look AI-made

Look for these on every pass, and replace them with a decision:

- Purple or blue gradient hero, big centred headline, two buttons, then three icon cards.
- Every section the same width, rhythm and card style, with a fade-up on each one.
- Inter or a default system font with no typographic personality on a marketing page.
- Vague words: "elevate", "seamless", "solutions", "unlock", "effortless".
- Stock-looking people, floating 3D blobs, decorative emoji as icons.
- Equal visual weight everywhere, so nothing is clearly the most important thing.
- Fake precision: invented stats, testimonials and logos used to fill space.

## Layout and hierarchy

- One clear focal point per screen. Squint at the screenshot: the most important thing should still
  win.
- Vary the rhythm: a full-bleed moment, a tight text column, a dense proof block. Contrast of scale
  is what makes a page feel designed.
- Use a spacing scale and hold to it. Align to real edges, because small misalignments read as cheap.
- Design the phone first. For most local and consumer businesses the majority of paid and organic
  visits are on phones, and the main action must be reachable with a thumb.
- Keep the customer's action visible and specific ("Get my price" beats "Learn more").

## Type

- Pair one expressive face with one that reads well small. Use a scale with real jumps.
- Marketing body 16–18px, line length 45–75 characters, tighter tracking on big headlines.
- Self-host or preload fonts, use `font-display: swap`, and load only the weights you use.
- Translations run longer than English (French and German by about 20–30%). Test every language,
  including buttons and nav.

## Colour

- Use tokens only. One dominant colour, one accent, real neutrals with a slight tint.
- Body text at least 4.5:1 contrast, large text and UI at least 3:1.
- In dark themes use lifted surfaces rather than pure black, and desaturate accents.

## Motion

Motion explains change, directs attention or adds one memorable moment. If it does none of those,
cut it.

- Durations: 120–200ms for UI feedback, 250–450ms for entrances, longer only for signature moments.
- Easing: ease-out for arriving, ease-in for leaving, and springs for things that are dragged. Avoid
  linear except for constant loops.
- Animate `transform` and `opacity`. Animating layout or heavy blur causes jank on phones.
- Stagger within a group by 30–60ms, and don't animate every section on scroll.
- Never hide content behind an animation that may not run: the page must read fine with no JS.
- Honour `prefers-reduced-motion` with a real alternative, not just a shorter version.

Choosing the tool:

| Need | Use |
|---|---|
| Hover, entrance, simple scroll reveal | CSS transitions and keyframes, `IntersectionObserver` |
| Scroll-linked effects | CSS scroll-driven animations with a fallback |
| Moving between views | View Transitions API with a fallback |
| Complex timelines or pinned scroll | GSAP, only where it earns its weight |
| React choreography, gestures | Motion (Framer Motion), only in React |
| Vector animation from design | Lottie or Rive |
| 3D | Three.js, lazy loaded, with a static fallback for phones |
| Real footage feel | A hero video loop (`tools.md`) |

Check what the project already uses first, and weigh any new animation library against the
project's bundle size before adding it.

## Performance targets

Beautiful and slow loses the visitor, and the ad click was paid for.

- Good Core Web Vitals on a phone: LCP under 2.5s, INP under 200ms, CLS under 0.1.
- Images: AVIF or WebP, `srcset` and `sizes`, explicit width and height. Lazy load below the fold,
  and never the hero image.
- Hero video: under about 2MB on phones, muted, `playsinline`, a poster image, and don't load it at
  all under reduced motion or `save-data`.

## Accessibility and SEO

- Semantic HTML first: real headings in order, `button` and `a` used correctly, labels on inputs.
- Visible focus, full keyboard use, and tap targets of at least 44px on phones.
- Useful alt text on images that carry meaning, empty alt on decorative ones.
- Unique title and description per page, one H1, `lang` and `hreflang` on EN/FR, and structured data
  only where it's true.

## Copy

Say the specific thing a real person would say. Short sentences. On a multilingual site, write each
language as itself rather than translating word for word, in the regional variant and register the
audience expects. Check which words people actually search in each language (Search Console, ad
search terms) and use them in headings and titles.
