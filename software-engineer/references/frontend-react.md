# Frontend: React

Last checked: December 2026. Building React apps that stay correct and fast: what changed in
React 19.x and the React Compiler, where state should live, hooks and effects without the
classic bugs, data fetching with TanStack Query, forms, performance, Vite, routing, CSS
architecture with design tokens and light/dark theming, layout correctness, accessibility, PWAs
and service-worker updates, and i18n. Language-level JS/TS is in `javascript-typescript.md`;
mobile wrappers in `mobile-apps.md`. Facts checked against react.dev, vite.dev, MDN and the npm
registry in December 2026.

## Versions and what changed

| Thing | Current (Dec 2026) | What to know |
|---|---|---|
| React | **19.3** (2026-09-09) | Stable `<ViewTransition>`, `addTransitionType`, Fragment refs, `browser()` from `react-dom` to skip server rendering for a subtree, Trusted Types support |
| React 19.2 | 2025-10-01 | `<Activity>` (hide a subtree but keep its state), `useEffectEvent`, Performance Tracks in Chrome DevTools |
| React 19.0 | 2024-12-05 | Actions, `useActionState`, `useOptimistic`, `useFormStatus` (react-dom), `use()`, `ref` as a normal prop (no `forwardRef`), `<Context value>` as provider, `<title>`/`<meta>` hoisted to `<head>` |
| React 19 removals | | `ReactDOM.render`/`hydrate`, string refs, legacy context, `propTypes` and function-component `defaultProps` are gone; use `createRoot` and default parameters |
| React Compiler | **1.0** (2025-10-07) | Automatic memoisation at build time; works with React 17+ (`react-compiler-runtime` below 19); on by default in Expo SDK 54+ |
| Create React App | Deprecated (2025-02-14) | New apps: Vite or a framework |
| Vite | 8.4, `@vitejs/plugin-react` v6 | Rolldown bundler, Oxc for Fast Refresh, no Babel by default |
| TanStack Query | v5 | `gcTime` (was `cacheTime`), one object argument, `isPending` |
| React Router | v8 on npm | Or TanStack Router for fully typed search params |

**Security:** a critical remote-code-execution flaw in **React Server Components** was disclosed
on 2025-12-03 (fixed in 19.0.1, 19.1.2, 19.2.1), followed by DoS and source-exposure fixes on
2025-12-11. A client-only Vite SPA doesn't run RSC, but any Next.js or RSC framework app on
19.0 to 19.2 must be on a patched version.

**Behaviour changes in 19.3 that can surface bugs:** Strict Mode now double-invokes effects
during hydration too, and transitions render independently (a slow one no longer blocks others).

### React Compiler: adopt or not

The compiler memoises components and values automatically, so most hand-written `useMemo`,
`useCallback` and `React.memo` become unnecessary. It assumes your code follows the Rules of
React (pure render, no mutation of props or state); code that breaks them is skipped or behaves
differently.

- **New code:** rely on it; use `useMemo`/`useCallback` only where you need a stable identity on
  purpose (an effect dependency).
- **Existing code:** leave existing memoisation in place; removing it can change output. Adopt
  incrementally (per directory or `compilationMode: 'annotation'` with `"use memo"`), with
  end-to-end tests. **Pin the compiler to an exact version** if test coverage is thin.
- **Lint first, even without the compiler:** `eslint-plugin-react-hooks` (latest, `recommended`
  preset) now carries the compiler's diagnostics (`set-state-in-render`, `set-state-in-effect`,
  `refs`). Remove the old `eslint-plugin-react-compiler`.
- **Vite 8 setup:** `@vitejs/plugin-react` v6 exposes `reactCompilerPreset()` used with
  `@rolldown/plugin-babel` and `babel-plugin-react-compiler`; an experimental Rust port is
  enabled with `react({ compiler: true })` plus the `oxc-transform-react` package.

```js
// vite.config.js (Vite 8, plugin-react v6), stable Babel path
import babel from '@rolldown/plugin-babel'
import react, { reactCompilerPreset } from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

export default defineConfig({
  plugins: [react(), babel({ presets: [reactCompilerPreset()] })],
})
```

## Where state lives

Most React bugs are state in the wrong place, or the same fact stored twice.

| Kind of state | Put it in | Not in |
|---|---|---|
| Data from the server | TanStack Query (or SWR, RTK Query, a framework loader) | `useState` + `useEffect` fetch copies that go stale |
| Anything that should survive reload or be shareable (filters, tab, selected id, date) | The URL (path or search params) | Component state that resets on refresh |
| Form inputs | The form (uncontrolled + Actions, or React Hook Form) | A global store |
| UI state for one component | `useState` / `useReducer` | Context |
| Shared client state that changes rarely (theme, current user, locale) | Context | Prop drilling through 6 levels |
| Shared client state that changes often | A small store (Zustand, Jotai, Redux Toolkit) with selectors | Context, which re-renders every consumer on every change |
| Values computable from other state | Compute during render | A second `useState` kept in sync by an effect |

**Reset state with `key`**: `<CustomerForm key={customerId} />` gives a fresh form per customer,
instead of an effect that copies props into state.

## Effects and hooks without the classic bugs

Effects synchronise React with something outside it (a subscription, a socket, a non-React
widget, `document.title`). Many effects in a codebase are a smell.

| You wrote an effect to | Do instead |
|---|---|
| Compute a value from props/state | Compute it in render |
| Fetch data | TanStack Query, a router loader, or `use()` with a cached promise |
| Respond to a click | Do it in the event handler |
| Copy a prop into state | Use the prop, or `key` to reset |
| Chain state updates (A changes so set B, B changes so set C) | Compute all of it in one handler or reducer |
| Read the latest value inside a subscription without resubscribing | `useEffectEvent` (19.2+) |

**Traps:**

- **Stale closures:** a callback created in an earlier render sees that render's values. Keep
  `react-hooks/exhaustive-deps` as an error; reach for `useEffectEvent` or a functional update
  (`setCount(c => c + 1)`) rather than silencing it.
- **Missing cleanup:** subscriptions, timers, sockets and `AbortController`s need a cleanup
  function. Strict Mode mounts, unmounts and remounts in development to expose exactly this; a
  bug that only appears in dev usually means missing cleanup, not a Strict Mode problem.
- **Race conditions:** a slow response for an old id overwrites a fast one for the new id.

```jsx
// If you must fetch in an effect: abort, and ignore late responses
useEffect(() => {
  const ctl = new AbortController()
  fetch(`/api/customers/${id}`, { signal: ctl.signal })
    .then(r => (r.ok ? r.json() : Promise.reject(new Error(r.statusText))))
    .then(setCustomer)
    .catch(err => { if (err.name !== 'AbortError') setError(err) })
  return () => ctl.abort()
}, [id])
```

- Hooks run in the same order every render: no hooks in conditions, loops or after an early
  `return`.
- Never mutate state or props; React compares by reference, and the compiler relies on it.

## Data fetching with TanStack Query (v5)

```jsx
const { data, isPending, error } = useQuery({
  queryKey: ['customers', tenantId, { search, page }],   // every input that changes the result
  queryFn: ({ signal }) => api.listCustomers({ search, page }, { signal }),
  staleTime: 30_000,
  placeholderData: keepPreviousData,                      // no flash of empty table on page change
})

const save = useMutation({
  mutationFn: api.updateCustomer,
  onSuccess: () => queryClient.invalidateQueries({ queryKey: ['customers', tenantId] }),
})
```

| Setting | Default | Trap |
|---|---|---|
| `staleTime` | 0 | Every mount and window focus refetches. Set per query type (seconds for lists, minutes for reference data) |
| `gcTime` | 5 min | Unused cache stays in memory that long; fine |
| `retry` | 3 (queries) | Retrying a 401/403/404 wastes time; return `false` for 4xx in `retry` |
| `refetchOnWindowFocus` | true | Usually good: a phone user returning to the app sees fresh data |

- **The query key must include everything the result depends on**, including tenant or user id.
  Missing inputs mean one tenant's cached data shows on another's screen.
- **On logout or account switch call `queryClient.clear()`**, or the next user on a shared
  device briefly sees the previous user's data.
- Realtime: on an SSE or websocket message, `invalidateQueries` for the affected keys instead of
  patching caches by hand.
- Optimistic updates: snapshot in `onMutate`, roll back in `onError`, invalidate in `onSettled`.

## Forms

- React 19 Actions: `<form action={submit}>` with `useActionState` for result and pending state,
  `useFormStatus` in a child button for "Saving...". Good for simple forms and server actions.
- Complex forms (dynamic rows, cross-field rules): React Hook Form or TanStack Form, with a Zod
  schema shared with the API types.
- **Always validate again on the server**; client validation is UX.
- Controlled inputs must never receive `null` or `undefined`: `value={customer.phone ?? ''}`, or
  React warns about switching from uncontrolled to controlled and the field misbehaves. Convert
  `''` back to `null` on submit if the API expects it.
- Disable submit while pending (double-submit creates duplicates); better, send an idempotency
  key (`apis-integrations.md`).
- Keep unsent drafts for long forms (`sessionStorage` wrapped in try/catch), so a reload or an app
  switch on a phone doesn't lose work.

## Performance

**Measure first:** React DevTools Profiler ("why did this render?"), Chrome Performance panel
with React's Performance Tracks (19.2+), Lighthouse and real-user Core Web Vitals
(`performance-scaling.md`).

| Symptom | Likely cause | Fix |
|---|---|---|
| Typing lags | Whole tree re-renders per keystroke; context value recreated each render | Move state down; split context; the compiler; `useDeferredValue` for the expensive part |
| Long list scrolls badly | Thousands of DOM nodes | Virtualise (TanStack Virtual, react-window) past a few hundred rows |
| Rows lose input focus or state when reordered | `key={index}` | Stable ids as keys |
| Slow first load | One big bundle | Route-level `lazy()` + `Suspense`; check the Vite build report; drop heavy dependencies (date and chart libraries) |
| UI freezes on a big update | Synchronous heavy render | `startTransition` so input stays responsive |
| Layout shift | Images without size, late fonts | Set `width`/`height` or `aspect-ratio`; `font-display: swap` with a matched fallback |

## Vite for React apps

- `server.proxy` sends `/api` to the backend in development, so cookies and CORS behave like
  production.
- **`VITE_*` variables are public**: they are inlined into the bundle.
- Production caching: hashed assets (`/assets/index-a1b2c3.js`) get
  `Cache-Control: public, max-age=31536000, immutable`; **`index.html` and `sw.js` get
  `no-cache`**, or users run old code for days.
- `vite build` succeeding proves very little: lint (`no-undef`, `react/jsx-no-undef`, hooks
  rules) and `tsc --noEmit` are the gates.

## Routing

- Keep navigable state in the URL; deep links and the back button then work for free.
- Lazy-load route components; give each route an error boundary and a 404.
- Client-side route guards are UX only. **The server enforces every permission** on every API
  call.
- After a deploy, an open tab may request a chunk that no longer exists ("Failed to fetch
  dynamically imported module"). Keep old hashed assets on the server for a few days, and catch
  that error once to reload the page.

## CSS architecture, design tokens and theming

Put every colour, spacing step, radius and shadow in **CSS custom properties (tokens)** and use
only tokens in components.

```css
:root {
  --bg: #ffffff; --surface: #f6f7f9; --border: #d9dde3;
  --text: #14171c; --text-muted: #5b6472; --accent: #3b5bdb;
  color-scheme: light;
}
:root[data-theme="dark"] {
  --bg: #0f1115; --surface: #171a21; --border: #2a2f3a;
  --text: #e8eaee; --text-muted: #9aa3b2; --accent: #7c95ff;
  color-scheme: dark;
}
.card { background: var(--surface); border: 1px solid var(--border); color: var(--text); }
```

- **No hard-coded hex in components.** One hard-coded `#1e1e1e` background is the dark card that
  shows up in light mode.
- `color-scheme` makes native controls, scrollbars and autofill follow the theme.
- Follow `prefers-color-scheme` until the user picks; store the choice; set `data-theme` from a
  tiny inline script in `index.html` **before first paint**, or the page flashes the wrong theme.
- **Canvas, SVG chart and map libraries don't read CSS variables** for many colours. Pass colours
  from JS (`getComputedStyle(document.documentElement).getPropertyValue('--text')`, or a
  `useTheme()` hook) and re-render on theme change. Test the toggle live, not just a reload.
- Pick one styling approach per app: CSS Modules (scoped, zero runtime), Tailwind (utility
  classes; still define colours as tokens), or plain CSS with a per-feature class prefix.
  Runtime CSS-in-JS costs render time and doesn't fit Server Components.
- Global class names collide across files; prefix by feature (`.je-*` for the job editor) and
  remember a CSS file may still be used by components outside the folder its JSX moved from.

## Layout correctness

| Bug | Cause | Fix |
|---|---|---|
| A form field pokes past its card | Grid track `1fr` has an automatic minimum of the content's min-content width | `grid-template-columns: repeat(2, minmax(0, 1fr))` |
| Text in a flex row won't truncate | Flex items default to `min-width: auto` | `min-width: 0` on the flex child, then `overflow: hidden; text-overflow: ellipsis; white-space: nowrap` |
| Long email or URL breaks the layout | Unbreakable string | `overflow-wrap: anywhere` |
| Checkboxes or values misalign across rows | Each row is its own flex line with a spacer | One grid for all rows so columns line up, whether or not a row shows its optional inputs |
| Full-height panel hidden behind the phone's toolbar | `100vh` includes browser chrome | `100dvh` |
| Content under the iPhone notch or home bar | No safe-area padding | `viewport-fit=cover` in the meta viewport, then `padding-bottom: env(safe-area-inset-bottom)` |
| `position: sticky` does nothing | An ancestor has `overflow: hidden` or `auto` | Remove it, or make that ancestor the scroll container |
| Modal under the header despite `z-index: 9999` | Different stacking contexts (`transform`, `opacity`, `filter` create one) | Render overlays in a portal or the native `<dialog>` |
| Page scrolls sideways on phones | One element wider than the viewport | Find it with `* { outline: 1px solid red }`; usually a fixed width, a table or a long word |

**Before calling a screen done:** test the longest realistic content (French labels, 60-character
names), both themes, every toggle and select state, a 360 px wide phone and a wide desktop. Most
misalignment appears only in one state.

## Accessibility

- Use real elements: `<button>` for actions, `<a href>` for navigation, `<label>` tied to every
  input. A `<div onClick>` is invisible to keyboards and screen readers.
- The native `<dialog>` with `showModal()` gives focus trapping, Escape to close and an inert
  background; return focus to the trigger on close.
- Visible focus styles (`:focus-visible`); never `outline: none` without a replacement.
- Contrast at least 4.5:1 for body text (WCAG 2.2 AA), in **both** themes. Muted text on a dark
  surface is the usual failure.
- Targets at least 24 by 24 CSS px (WCAG 2.2); 44 px is comfortable on phones.
- Announce async results (saved, error) with an `aria-live="polite"` region.
- Don't convey status by colour alone; add text or an icon.
- Respect `prefers-reduced-motion` for animations and view transitions.
- Tooling: `eslint-plugin-jsx-a11y`, axe in tests, and ten minutes with only the keyboard and a
  screen reader (VoiceOver, NVDA).

## PWAs and service workers

A PWA needs HTTPS, a web app manifest and a service worker (SW). `vite-plugin-pwa` (2.x) wraps
Workbox (7.x) for Vite.

| Request type | Strategy | Why |
|---|---|---|
| Hashed JS/CSS/fonts | Precache | Immutable; offline start |
| Navigation (`index.html`) | Network-first with a cached fallback, or precached shell updated with the SW | Users get new releases, still open offline |
| Images, non-critical GETs | Stale-while-revalidate | Fast, refreshed in the background |
| API reads with personal data | Network-only, or a cache cleared at logout | A shared device must not show the last user's data |
| Mutations (POST, PUT, DELETE) | Network-only; queue offline writes explicitly | Replaying writes blindly creates duplicates; use idempotency keys |

**The update flow** (where most PWA bugs live): a new SW installs and then **waits** until every
tab of the old version closes, which on a phone may be never. Show an "Update available" prompt;
on accept, tell the waiting SW to `skipWaiting`, and reload when `controllerchange` fires.
`vite-plugin-pwa` offers `registerType: 'prompt'` (you show the prompt) or `'autoUpdate'`.

```js
// main.jsx, with vite-plugin-pwa registerType: 'prompt'
import { registerSW } from 'virtual:pwa-register'

const updateSW = registerSW({
  onNeedRefresh() { showUpdateBanner(() => updateSW(true)) },  // true: activate, then reload
  onOfflineReady() { /* optional "ready to work offline" toast */ },
})
```

**Traps:**

- Workbox skips precaching files over `maximumFileSizeToCacheInBytes` (2 MiB default) with only a
  build warning; a big chunk silently breaks offline start. Split it or raise the limit.
- **An installed PWA resumed from the background may never check for a new SW.** Browsers check
  on navigation, and an app kept open or resumed doesn't navigate. Call `registration.update()`
  on an interval and on `visibilitychange`, for example
  `registerSW({ onRegisteredSW(_, r) { r && setInterval(() => r.update(), 3600e3) } })`, and keep
  a version endpoint as a backstop the app can compare against.
- Browsers bypass their HTTP cache when checking the SW script (`updateViaCache: 'imports'` by
  default), but a CDN or proxy that caches `sw.js` still serves the old one. Send it with
  `Cache-Control: no-cache` and exclude it from CDN caching.
- Changing the SW scope or file name leaves the old SW running; ship a self-unregistering SW at
  the old path when moving.
- **iOS/Safari:** web push works only for PWAs added to the home screen (iOS 16.4+), Background
  Sync is Chromium-only, and storage for sites not used for a while can be evicted. Don't build
  critical flows (clock-in, offline job notes) on those features without a fallback; see
  `mobile-apps.md` for when a native wrapper is the answer.
- Test updates on a real phone with the app installed, across two deploys.

## i18n

- Use a message library with ICU plurals and placeholders (FormatJS/react-intl, i18next, Lingui);
  never build sentences by concatenation (`"You have " + n + " jobs"` breaks plurals and word
  order).
- Format with `Intl` (numbers, currency, dates, relative time, lists) using the user's locale and
  an explicit time zone; sort names with `Intl.Collator`.
- Translated text runs 20 to 30 % longer (French, German); design layouts for the long version.
- Set `<html lang>`; use logical CSS properties (`margin-inline-start`) if RTL may come.
- Keep the source language and translations in one file per locale or one keyed object, and add a
  test that every key exists in every locale.

## Review checklist

- Server state in a query cache with complete keys; cache cleared on logout?
- No effect that could be a computation, an event handler or a `key`?
- Lint passes with hooks rules as errors; no undeclared components or variables?
- Controlled inputs null-safe; submit disabled while pending; server validates?
- Tokens only, both themes checked live, including charts and maps?
- Grid tracks `minmax(0, 1fr)`, long-content and narrow-phone checks done?
- Keyboard and screen-reader basics work; contrast passes in both themes?
- `index.html` and `sw.js` not long-cached; update prompt tested across a real deploy?

Related: `javascript-typescript.md`, `mobile-apps.md`, `performance-scaling.md`, `testing.md`,
`security.md`.
