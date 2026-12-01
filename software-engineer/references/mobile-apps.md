# Mobile apps

Last checked: December 2026. Shipping apps to phones: choosing between a PWA, a web wrapper
(Capacitor), React Native with Expo, Flutter and fully native; store requirements, review and
signing; push notifications (APNs, FCM, web push); offline storage and sync; background location
rules; deep links; crash reporting; and keeping old app versions working. Store rules change
every year, so dated facts below come from developer.apple.com, developer.android.com,
reactnative.dev and expo.dev as of December 2026; check those pages before a release. React and
web details are in `frontend-react.md`.

## Choosing an approach

| Approach | Use when | Strengths | Watch out for |
|---|---|---|---|
| **PWA** (installable web app) | Mostly forms, lists, dashboards; users can be told to "Add to Home Screen" | One codebase, instant updates, no store review | iOS: push only once added to the home screen (iOS 16.4+), no Background Sync, storage can be evicted, no background location. Hard to discover |
| **Capacitor** (current major 9) | You already have a good web app and need a few native APIs (push, camera, biometrics, files) and a store listing | Reuses the web app almost as is; native plugins when needed | It's a WebView: heavy lists and animation feel less native. **Apple rejects apps that are only a website in a wrapper** (guideline 4.2, minimum functionality); add real native value |
| **React Native + Expo** (SDK 58, React Native 0.88) | A React team needs a real native app: background location, rich offline, native navigation feel | Native UI, shares TS logic and skills with the web app, EAS builds and over-the-air (OTA) JS updates | Native modules and upgrades still need care; the New Architecture is mandatory now (below) |
| **Flutter** | Team knows or will learn Dart; pixel-identical custom UI on both platforms | Fast, consistent rendering, strong tooling | Separate language from the web stack; less code sharing with a React app |
| **Native** (Swift/SwiftUI, Kotlin/Jetpack Compose) | Deep platform features (widgets, watch, CarPlay, heavy media, AR), best performance, or one platform only | Full access to everything the first day an OS ships | Two codebases, two skill sets |

**Decision rule:** start with the PWA if its limits don't touch a core flow. If one core flow needs
native behaviour (reliable push on iPhone, background location, offline clock-in), Capacitor
wrapping the existing app is the cheapest step; move to React Native when the native surface
grows beyond a handful of plugins, or the UI must feel fully native.

## React Native and Expo in 2026

- **The New Architecture is the only architecture.** On by default since React Native 0.76
  (October 2024); the legacy architecture was frozen in 0.80 and **removed in 0.82** (October
  2025), with legacy components removed in 0.84. A library that only supports the old bridge
  won't work; check its New Architecture support before adopting it.
- **Hermes V1 is the default engine** since 0.84 (February 2026); precompiled iOS binaries are
  the default too (faster clean builds).
- 0.88 (October 2026) ships React 19.3; 0.87 made the strict TypeScript API the default and raised
  toolchain minimums (Node 22, AGP 9, Kotlin 2.0+).
- `SafeAreaView` from `react-native` is deprecated (0.81); use `react-native-safe-area-context`.
  Android 15+ draws edge-to-edge for apps targeting API 35+, so test insets on Android too.
- **Expo SDK 58** (2026-10-15) uses React Native 0.88, builds against the iOS 27 SDK, needs Node
  22.13+, 24.3+ or 26+ (odd-numbered Node lines are unsupported), and turns on R8 minification
  for Android release builds by default (upload the mapping file to your crash reporter). The
  React Compiler is on by default since SDK 54.
- **Expo Go is for learning, not for your app.** Each Expo Go release supports only the latest
  SDK, and background tasks, custom native code and many push setups need a **development build**
  (`npx expo run:ios`, or an EAS development build).
- Upgrade one SDK at a time, following the official upgrade guide, with `npx expo install --fix`
  to align package versions, and `npx expo-doctor` to catch mismatches.

## Store requirements and review

### Apple App Store (dated requirements)

| Since | Requirement |
|---|---|
| 2024-05-01 | Privacy manifest: declared reasons for "required reason" APIs (file timestamps, `UserDefaults`, disk space, boot time), **including inside third-party SDKs** |
| 2025-01 / 2025-02 | APNs servers use a new certificate (SHA-2 root "USERTrust RSA Certification Authority"); servers calling APNs must trust it |
| 2026-01-31 | New age-rating questionnaire must be answered for every app |
| 2026-04-28 | Uploads built with **Xcode 26+** and the iOS 26 SDK |
| 2026-09-09 | Uploaded iOS/iPadOS apps must have a minimum deployment target of iOS 13 or later |

### Google Play (dated requirements)

| Since | Requirement |
|---|---|
| Now | Apps targeting Android 15+ must support **16 KB memory pages** on 64-bit devices; **from 2027-02-01 Play refuses updates that don't**. Pure Java/Kotlin apps already comply; anything with native `.so` libraries (React Native and Flutter apps always; Capacitor apps when a plugin ships one) needs AGP 8.5.1+ and NDK r28+ or rebuilt `.so` files (React Native supports it since 0.77). Check with Android Studio's APK Analyzer |
| 2026-08-31 | New apps and updates must **target API 36 (Android 16)**; existing apps must target 35+ to stay visible to new users on newer Android (the extension window ran to 2026-11-01) |

### Getting through review

| Rejection cause | Prevent it |
|---|---|
| Reviewer can't log in | Provide a working demo account and any test data in the review notes |
| Account creation without in-app deletion | Both stores require a way to delete the account (Apple in-app; Google in-app and via a web link) |
| "Just a website" | Native features users can see: push, offline, camera, biometrics |
| Permission prompt without context | Ask at the moment of use, with a purpose string that says why in plain words |
| Background location without clear need | Justify in the review notes; Google Play also needs a declaration form and usually a video |
| Payments | Digital content unlocked in the app must use in-app purchase on iOS (rules vary by region since 2024 to 2025 court and EU decisions); **payment for physical goods and services used outside the app** (a cleaning visit, a delivery) may use your own payment processor |
| Crashes on the reviewer's device | Test a release build on a real device and the oldest supported OS |

Ship through **TestFlight** and Play **internal/closed testing tracks** first. Use phased release
(App Store, 7 days) and staged rollout percentages (Play) so a bad build reaches few users.

### Signing

- iOS: certificates and provisioning profiles; let EAS or Xcode automatic signing manage them,
  and keep the Apple account's two-factor access with more than one person.
- Android: with Play App Signing, Google holds the **app signing key**; you hold an **upload
  key**. Losing the upload key is recoverable through Play support; losing a self-managed
  signing key (outside Play App Signing) means you can never update the app. **Back up keystores
  and passwords in a secrets manager.**
- Version numbers: iOS build number (`CFBundleVersion`) and Android `versionCode` must increase
  on every upload; automate it (EAS `autoIncrement`).

## Old app versions never go away

Users don't update. A release you ship today will still be calling your API in a year.

- **Never break the API for existing app versions**: add fields, don't rename or remove them;
  keep old endpoints until analytics show the old versions gone. See `apis-integrations.md` on
  versioning.
- Send the app version in a header on every request; log it; alert on errors by version.
- Build a **minimum supported version** check from day one: the app asks the server at launch and
  shows a blocking "Please update" screen if it's too old. Without it, a security fix can't be
  enforced.
- **OTA updates** (EAS Update, Capacitor live update services) replace the JS bundle without
  review. Apple permits downloaded interpreted code that doesn't change the app's primary purpose.
  An OTA bundle must match the native **runtime version** it was built for; JS that calls a
  native module missing from the installed binary crashes on launch. Native changes need a store
  build.

## Push notifications

| Channel | How | Traps |
|---|---|---|
| **APNs** (iOS) | Token-based auth with a `.p8` key (doesn't expire; one key for all apps in the team), topic = bundle id | Development builds get **sandbox** tokens; sending them to the production endpoint fails with `BadDeviceToken`. Certificate-based auth expires yearly |
| **FCM** (Android, optionally iOS) | HTTP v1 API, OAuth 2 with a service account | The legacy FCM HTTP and XMPP APIs were shut down in 2024; old server keys stop working. Android 13+ needs the `POST_NOTIFICATIONS` runtime permission; Android 8+ needs notification channels; Doze delays normal-priority messages |
| **Expo push service** | Expo relays to APNs and FCM with one token format | Still configure APNs key and FCM credentials in EAS; handle receipts to find dead tokens |
| **Web push** (PWA) | VAPID keys and the Push API | iOS: only for home-screen PWAs, permission asked from a user gesture |

**Server-side rules:**

1. Store tokens per device (user id, platform, app version, last seen). A user has several
   devices; tokens change; refresh the token on every launch.
2. **Delete tokens** the provider reports as invalid (APNs `410 Unregistered`, FCM
   `UNREGISTERED`) and on logout, or the next person to log in on that phone gets the previous
   user's notifications.
3. Make sends idempotent and rate-limited; queue them (`caching-queues-redis.md`) instead of
   sending inside the request.
4. **Lock screens are public.** Don't put addresses, door codes, health or payment details in the
   notification text; send "New message" and fetch the content in the app.
5. **Delivery is best-effort.** Never make a push the only way someone learns something critical
   (a cancelled shift): keep it visible in the app and, if needed, send SMS or email too.
6. Ask for permission when the user does something that benefits from it, not at first launch;
   iOS lets you ask once.

## Offline and sync

Decide early which screens must work offline and what happens to writes made offline.

- **Local store**: SQLite (`expo-sqlite`, op-sqlite), or a sync-oriented layer on top (WatermelonDB,
  PowerSync, ElectricSQL). Key-value storage (`AsyncStorage`, `localStorage`) is for settings,
  not records.
- **Outbox pattern for writes**: save the change locally and append it to an outbox table; a
  sender drains the outbox when online, with retries and backoff. Each change carries a
  **client-generated UUID** (UUIDv7 sorts by time) used as an **idempotency key**, so a retry
  after a timeout doesn't create a duplicate.
- **Pulling changes**: use a server-issued cursor (a monotonic sequence or `(updated_at, id)` set
  by the database), never "everything since the device's clock time": device clocks are wrong,
  and updates committed in the same second get skipped.
- **Deletes need tombstones** (a `deleted_at` row the client can sync), or deleted records
  reappear from other devices.
- **Conflicts**: pick a rule per entity. Server-authoritative with clear rejection messages works
  for most business apps; last-write-wins per field is simple but silently drops edits; merging
  (CRDTs) is for collaborative editing. Show the user when their offline change was rejected.
- **Photos and files**: queue uploads separately, compress first, resume on failure, and don't
  assume the OS lets uploads continue in the background (iOS allows background `URLSession`
  transfers; JS timers don't run).
- Test offline paths deliberately: airplane mode mid-save, app killed with items in the outbox,
  two devices editing the same record.

## Background location

Both platforms have tightened this every year. Plan for the strictest reading.

| | iOS | Android |
|---|---|---|
| Permission levels | When In Use, then Always (iOS asks for Always in a later, separate prompt); precise or approximate (user's choice) | Foreground (`ACCESS_FINE`/`COARSE_LOCATION`), then **background** (`ACCESS_BACKGROUND_LOCATION`) requested separately; on Android 11+ the user grants it only in Settings |
| Continuous tracking | `location` background mode; the user sees a location indicator | A **foreground service** of type `location` with a visible notification (Android 14+ requires the type to be declared) |
| Wake-ups without continuous tracking | Region monitoring (geofences, max 20 regions per app) and significant-location changes can relaunch the app | Geofencing API (max 100 geofences per app per device); work scheduled with WorkManager |
| Kills | A user swiping the app away stops continuous updates; region monitoring still relaunches it | Doze and manufacturer battery savers delay or kill background work; some OEMs are aggressive |
| Store review | Justify in review notes | Play Console declaration plus a demo video; rejected if the feature isn't core |

**Practical rules:**

- Geofence arrival and departure (clock-in when the worker arrives at the job) is far cheaper on
  battery and easier to justify than continuous tracking.
- Geofence events are approximate (tens to hundreds of metres, delays of minutes); design
  check-in flows with a manual fallback and server-side sanity checks (distance from the address,
  plausible times).
- Expo: `expo-location` with `expo-task-manager` for background updates; requires a development
  build.
- Tracking employees has legal and trust implications: tell people what is collected and when,
  collect only during work, and check local privacy law (consent and purpose rules vary by
  province, state and country).

## Deep links and app links

- **iOS Universal Links**: `apple-app-site-association` at
  `https://yourdomain/.well-known/apple-app-site-association`, served as JSON over HTTPS with no
  redirects, plus the Associated Domains entitlement.
- **Android App Links**: `/.well-known/assetlinks.json` listing the SHA-256 fingerprint of the
  **app signing key**. With Play App Signing, that is Google's key from the Play Console, not
  your upload key: the classic reason links open the browser in production but work in debug.
- Custom URL schemes (`myapp://`) can be claimed by any app; don't send secrets through them.
- Firebase Dynamic Links were shut down in August 2025; use platform links directly or a current
  link service.
- **OAuth in apps**: open the system browser session (`ASWebAuthenticationSession`, Android Custom
  Tabs; `expo-auth-session` wraps both) with PKCE. Embedded WebViews for login are blocked by
  Google and are a credential-phishing pattern.

## Crash reporting and monitoring

- Use a crash reporter (Sentry, Firebase Crashlytics, Bugsnag or similar) from the first
  TestFlight build.
- **Upload symbol files for every build**: iOS dSYMs, Android R8/ProGuard mapping files, and
  JS source maps for the Hermes bundle (including every OTA update). Without them, stack traces
  are unreadable.
- Tag events with app version, build number, OTA update id, OS version and device model.
- Watch App Store Connect crash reports and Play Console Android vitals: crash and ANR (App Not
  Responding) rates above Google's bad-behaviour thresholds reduce store visibility.
- Log the API errors the app sees, by app version, server-side as well; many "app bugs" are API
  changes old versions can't handle.

## Security on the device

- Anything in the app bundle (API keys, URLs, feature flags) can be extracted. Keep secrets on
  the server; give the app only per-user tokens.
- Store tokens in the Keychain / Keystore (`expo-secure-store`, Capacitor secure storage
  plugins), not in `AsyncStorage` or `localStorage`.
- Certificate pinning blocks some interception attacks but bricks the app when certificates
  rotate unexpectedly; if you pin, pin to the public key with a backup key and a remote kill
  switch.
- Root and jailbreak detection raises the cost of tampering only slightly; never rely on it for
  authorisation. The server checks everything (`security.md`).
- Clear cached personal data and push tokens at logout; shared work phones are common.

## Release checklist

- Release build tested on a real, older device in both light and dark mode, with large text?
- Permissions requested in context, purpose strings clear, privacy manifest and data-safety form
  accurate (including SDKs)?
- Demo account and notes for reviewers; account deletion present?
- Target SDK and Xcode versions meet the current store deadlines?
- Version and build numbers incremented; symbols, mapping files and source maps uploaded?
- API still serves the previous two or more app versions; minimum-version check in place?
- Push tokens registered, refreshed, deleted on logout; sensitive data kept off lock screens?
- Offline: outbox survives app kill; retries are idempotent; conflicts are visible to the user?
- Staged or phased rollout set; crash dashboards watched for the first days?

Related: `frontend-react.md`, `apis-integrations.md`, `security.md`, `caching-queues-redis.md`,
`devops-infrastructure.md`.
