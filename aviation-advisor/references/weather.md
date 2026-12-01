# Aviation weather: METAR, TAF, forecasts, icing, thunderstorms, turbulence, fog, cold weather

Last checked: December 2026. How to read aviation weather reports and forecasts in Canada, the US, the UK
and Europe, with decoded examples, and the hazards that cause accidents: icing, thunderstorms, wind
shear, turbulence, low cloud and fog, mountain weather, density altitude and cold temperatures. This is
for understanding and study. **A legal pre-flight weather briefing comes from the official sources**
(NAV CANADA, the FAA's flight service and aviationweather.gov, the Met Office, national met services),
and the pilot in command makes the go/no-go decision. `scripts/aviation_calc.py` decodes METARs.

## Where official weather comes from

| | Canada | US | UK | EU |
|---|---|---|---|---|
| Provider | NAV CANADA with Environment and Climate Change Canada | National Weather Service, Aviation Weather Center | Met Office (the UK's aviation met authority) | National met services; the World Area Forecast Centres (London and Washington) for upper winds and significant weather |
| Briefing | NAV CANADA flight planning website and flight information centres (FIC), phone 1-866-WXBRIEF | aviationweather.gov; Flight Service (1-800-WX-BRIEF) | Met Office aviation briefing service (free registration) | National briefing sites; Eurocontrol for flight plans |
| Area forecast | **GFA** (Graphic Area Forecast): clouds and weather chart, plus icing, turbulence and freezing level chart | **GFA** tool (Graphical Forecasts for Aviation) and **G-AIRMETs** | **Form 215** (UK low-level forecast, surface to 10,000 ft) and **Form 214** (spot winds and temperatures) | Low-level SIGWX charts and GAMET texts in many states |
| Hazard warnings | SIGMET, AIRMET | SIGMET, convective SIGMET, AIRMET / G-AIRMET (Sierra: IFR and mountain obscuration; Tango: turbulence, strong surface winds, low-level wind shear; Zulu: icing and freezing level) | SIGMET, AIRMET-style warnings in briefing products | SIGMET, AIRMET |

**PIREPs** (pilot reports) are the only direct observations of icing, turbulence and cloud tops. Read
them, and give them: "turbulence moderate, 6,000 ft, 20 NM west of the VOR" helps everyone behind you.

## Reading a METAR

A METAR is a routine surface observation, usually hourly. A **SPECI** is a special report issued when
conditions change significantly. Wind direction in METARs and TAFs is **true**; ATIS and tower winds are
**magnetic** (except in Canada's Northern Domestic Airspace, where everything is true).

**Canadian example**
`METAR CYUL 011800Z 24015G25KT 15SM -SHSN BKN030 OVC080 M02/M07 A2985 RMK SC5AC3 SLP112=`

| Group | Meaning |
|---|---|
| CYUL | Montreal-Trudeau (ICAO code) |
| 011800Z | 1st of the month, 1800 UTC |
| 24015G25KT | Wind from 240° true at 15 kt, gusting 25 |
| 15SM | Visibility 15 statute miles |
| -SHSN | Light snow showers |
| BKN030 OVC080 | Broken cloud at 3,000 ft AGL (the ceiling), overcast at 8,000 ft |
| M02/M07 | Temperature -2°C, dew point -7°C |
| A2985 | Altimeter 29.85 inHg |
| RMK SC5AC3 | Remarks: stratocumulus 5 oktas, altocumulus 3 oktas (cloud opacity, Canadian remark) |
| SLP112 | Sea-level pressure 1011.2 hPa |

**European example**
`METAR EGLL 011820Z 22012KT 9999 FEW020 BKN035 12/08 Q1008 NOSIG=`

| Group | Meaning |
|---|---|
| 22012KT | 220° true at 12 kt |
| 9999 | Visibility 10 km or more (metres; 0800 = 800 m) |
| FEW020 BKN035 | Few at 2,000 ft, broken at 3,500 ft |
| 12/08 | 12°C, dew point 8°C |
| Q1008 | QNH 1008 hPa |
| NOSIG | No significant change expected in the next 2 hours (trend) |

**Other codes you'll see**

| Code | Meaning |
|---|---|
| VRB03KT, 00000KT | Variable direction at 3 kt; calm |
| 200V260 | Wind direction varying between 200° and 260° |
| R06L/2600FT, R27/0550 | Runway visual range: runway 06L 2,600 ft; runway 27 550 m |
| FEW, SCT, BKN, OVC | 1-2, 3-4, 5-7, 8 oktas. **The ceiling is the lowest BKN or OVC layer** (or vertical visibility) |
| VV002 | Sky obscured, vertical visibility 200 ft |
| CB, TCU | Cumulonimbus, towering cumulus |
| CAVOK | Ceiling and visibility OK: visibility 10 km or more, no cloud below 5,000 ft (or the highest minimum sector altitude, if higher), no CB or TCU, no significant weather. Used outside North America |
| Intensity | - light, (none) moderate, + heavy, VC in the vicinity |
| Descriptors | MI shallow, BC patches, PR partial, DR low drifting, BL blowing, SH showers, TS thunderstorm, FZ freezing |
| Precipitation | DZ drizzle, RA rain, SN snow, SG snow grains, PL ice pellets, GR hail, GS small hail, UP unknown |
| Obscuration | BR mist (vis 5/8 SM or 1,000 m up to 6 SM or 5 km), FG fog (below 5/8 SM / 1,000 m), FU smoke, HZ haze, DU dust, SA sand, VA volcanic ash |
| AUTO, AO2 | Automated station; US automated station with precipitation sensor |
| RMK | Remarks (local formats vary) |

North America reports visibility in **statute miles** and altimeter in **inHg (A)**; elsewhere metres and
**hPa (Q)**. Cloud heights in METARs are **above ground level**; heights on area forecast charts are
usually **above sea level** (check the legend).

## Reading a TAF

A TAF (terminal aerodrome forecast) covers about 5 NM around the airport, usually for 24 or 30 hours (some
smaller airports 9 to 12 hours).

`TAF CYOW 011740Z 0118/0218 23012G22KT P6SM SCT025 BKN050`
`TEMPO 0118/0122 5SM -SHSN BKN020`
`FM020200 30010KT P6SM FEW030`
`BECMG 0208/0210 32015G25KT`
`PROB30 0212/0216 2SM -SN BKN012`
`RMK NXT FCST BY 012100Z=`

| Group | Meaning |
|---|---|
| 0118/0218 | Valid from the 1st at 1800 UTC to the 2nd at 1800 UTC |
| P6SM | More than 6 SM |
| TEMPO 0118/0122 | Temporary fluctuations lasting under an hour each, covering less than half the period |
| FM020200 | From the 2nd at 0200 UTC, conditions change completely to what follows |
| BECMG 0208/0210 | A gradual change during that window, then lasting |
| PROB30 | 30% probability (PROB40 also used; the US uses PROB30 only) |

Plan to the worst condition that applies at your time, including TEMPO and PROB groups when the rules
call for it (for example, IFR alternate rules and Canada's VFR over-the-top rule in CAR 602.116 specify
how to treat them). IFR alternate minima: see `flight-operations.md`.

## Quick estimates

- **Cloud base of cumulus** ≈ (temperature - dew point) / 2.5 × 1,000 ft AGL (°C). Example 20°C and 12°C:
  8 / 2.5 × 1,000 = **3,200 ft**. A small spread (3°C or less) and falling means fog or low cloud is likely.
- **Freezing level**: ISA cools about 2°C per 1,000 ft. With +8°C at the surface, the freezing level is
  roughly 4,000 ft above the surface. Real lapse rates vary; use the forecast freezing level.
- **Density altitude**: see the worked examples in `aerodynamics-performance.md`. Hot, high and humid
  days cut climb performance sharply.

## Hazards

### Icing

Airframe icing needs **visible moisture and temperatures at or below 0°C** at the airframe. Most icing
happens between 0 and -20°C; supercooled liquid is rare below about -40°C.

| Type | Forms in | Character |
|---|---|---|
| Rime | Small droplets, stratiform cloud, colder temperatures | Rough, milky, brittle, builds forward on leading edges |
| Clear (glaze) | Large droplets, cumuliform cloud, near 0°C | Smooth, hard, heavy, runs back before freezing, hard to remove |
| Mixed | Both | Rough, irregular shapes |
| **Freezing rain / freezing drizzle (SLD)** | Rain falling from a warm layer aloft into sub-zero air, or drizzle in shallow cloud | Very dangerous: forms beyond protected areas. **Exit immediately**: in freezing rain, the warmer air is usually above |
| Frost | Clear night, surface below freezing | A thin layer of frost on the wing can cut lift and raise stall speed substantially |

- **Takeoff with frost, ice or snow on critical surfaces is prohibited**: CAR 602.11 (Canada), 14 CFR
  91.527, 121.629 and 135.227 (US, by operation type), and the EU and UK Air Ops rules with their de-icing
  procedures. Clean aircraft concept: if it's on the wing, it comes off before flight. De-icing and
  holdover times: see `cabin-crew-ground.md` and the operator's procedures.
- **Canada**: CAR 605.30 bars taking off or continuing a flight when icing is reported or forecast
  along the route unless the aircraft has the required de-icing or anti-icing equipment (check the
  exact wording and exceptions in the regulation).
- **Flight into known icing** requires an aircraft certified for it (look for "approved for flight into
  known icing conditions" in the AFM). Many light aircraft with some anti-ice equipment are not.
- **Carburettor icing** can happen in clear air with high humidity at temperatures up to about +25°C or
  more; the FAA and the UK CAA publish carb icing probability charts. Use carb heat per the POH.
- **Induction and pitot icing**: use pitot heat as the POH says; know the symptoms of a blocked pitot
  (airspeed acting like an altimeter in climb or descent).

### Thunderstorms

A thunderstorm has every hazard at once: severe turbulence, hail (even in clear air beside or under the
anvil), lightning, severe icing, heavy rain, gust fronts, microbursts and tornadoes.

- **Stay well away.** The FAA's thunderstorm advisory circular (AC 00-24 series) and its AIM advise avoiding
  severe storms by at least **20 NM**, not flying under the anvil, and not trying to penetrate a line.
  Heavy precipitation on radar or datalink weather marks the storm core; datalink images can be **many
  minutes old**, so use them strategically, not to thread gaps.
- **Embedded CB** in layer cloud (common with warm fronts and in summer) is a reason not to go IFR in a
  light aircraft without on-board weather detection.
- **Life cycle**: cumulus (updrafts), mature (rain at the surface, up and down drafts, worst hazards),
  dissipating (downdrafts). A single cell lasts about an hour; multicell lines and supercells last longer.

### Wind shear and microbursts

- **Wind shear** is a change in wind speed or direction over a short distance: near thunderstorms, fronts,
  temperature inversions, and mechanical turbulence near hills or buildings.
- **Microbursts**: a small, intense downdraft below a storm or a virga shaft, typically less than 4 km
  (2.5 mi) across, lasting a few minutes; the FAA AIM says downdrafts can be as strong as 6,000 ft/min. A sudden
  airspeed gain (headwind) followed by a big loss (tailwind) on approach is the signature.
- **Escape** for transport aircraft is a trained manoeuvre (maximum thrust, pitch to the target, don't
  change configuration); for light aircraft, the principle is full power and a climb attitude at best
  angle or rate. **Follow the AFM or the operator's procedure.** Better still: don't take off or land
  with a storm near the airport.
- Low-level wind shear is reported in METAR remarks, ATIS, TAFs (WS group in the US) and by alerting
  systems at major airports.

### Turbulence

| Type | Cause | Tips |
|---|---|---|
| Convective | Thermals on sunny days, over land | Fly higher or early morning |
| Mechanical | Wind over hills, buildings, trees | Expect it on approach with strong wind; add speed per the POH |
| Mountain wave | Strong wind (about 25 kt or more) roughly perpendicular to a ridge, stable air above | Lenticular and rotor clouds are clues; severe downdrafts and rotor turbulence downwind. Cross ridges at 45° with height in hand |
| Frontal | Lifting along fronts | Often with cloud and precipitation |
| Clear air turbulence (CAT) | Near jet streams and wind shear aloft | PIREPs and SIGMETs; seat belts on |
| Wake turbulence | Wingtip vortices from other aircraft | Stay above and upwind of a heavy aircraft's path; land beyond its touchdown point, lift off before its rotation point; separation times per ATC (see `flight-operations.md`) |

**Reporting intensity**: light (slight changes), moderate (changes but control maintained, occupants
feel strain against belts), severe (large abrupt changes, momentary loss of control), extreme (aircraft
practically impossible to control, possible structural damage). In turbulence, slow to the
turbulence penetration speed or below VA / VO per the AFM.

### Low cloud, visibility and fog

**Continued VFR flight into instrument conditions** (VFR into IMC) remains one of the most deadly
general aviation accident types in every accident board's data. Set personal minimums above the legal
ones, plan an escape route, and turn back early. See `emergencies-safety.md` for inadvertent IMC.

| Fog | How it forms | Clears when |
|---|---|---|
| Radiation | Clear calm nights, moist air, cooling ground; valleys | Sun heats the ground and mixes it out, usually mid-morning |
| Advection | Warm moist air moving over cold ground or water (coasts, Gulf of St Lawrence, North Sea) | Wind direction changes; can persist for days |
| Upslope | Moist air pushed up rising terrain (Prairies toward the Rockies) | Wind changes |
| Frontal / precipitation | Rain falling into colder air saturates it | Front passes |
| Steam (sea smoke) | Very cold air over warmer water | Often over open water and lakes in winter |
| Ice fog | Extreme cold (below about -30°C) with moisture from towns, engines | Persistent in the far north |

Whiteout and flat light in snow, and haze into the sun, also destroy visual references without "bad
weather" on the report.

### Fronts and air masses (in short)

- **Cold front**: narrow band, cumuliform cloud, showers and storms, gusty winds, wind veers (turns
  clockwise in the northern hemisphere), temperature drops, visibility improves after.
- **Warm front**: wide area, layered cloud lowering over hundreds of miles, long periods of rain or snow,
  freezing rain on the cold side in winter, poor visibility.
- **Occluded and stationary fronts** mix the two. **Troughs** and **lows** bring weather; **highs** bring
  settled conditions but also haze, inversions and fog.

### Mountains

Winds accelerate through passes and over ridges; valleys can close in behind you; density altitude is
high. Many accident boards (TSB, NTSB) note mountain-flying accidents in light aircraft that entered
valleys they couldn't turn around in. Get mountain training before flying the Rockies, the Alps or the
Scottish Highlands, and see `helicopters-other.md` for bush and mountain flying.

### Cold weather operations

- **Preheat** engines below the temperature the engine maker and POH give (piston engine makers
  commonly specify somewhere between about -12°C and -6°C, 10°F to 20°F; check yours). Use engine and cabin covers.
- **Batteries** lose capacity in the cold; oil thickens; fuel vents and pitot tubes ice up.
- **Altimeters read too high in cold air**: the aircraft is lower than indicated. Rule of thumb: add
  about **4% of the height above the station for every 10°C below ISA**. Example: a sea-level airport at
  -30°C is 45°C below ISA; for a minimum altitude 1,000 ft above the airport, add about
  1,000 × 4% × 4.5 = **180 ft** (the ICAO formula gives about 186 ft). Use the official correction
  tables: TC AIM RAC 9.17.1 in Canada, the FAA's cold temperature restricted airports list in the US,
  and the AIP elsewhere. Correct procedure altitudes as those sources require, and tell ATC.
- **Snow and slush on runways**: braking action and runway condition codes (RWYCC 0 to 6, ICAO Global
  Reporting Format) and Canada's RSC/CRFI reports feed performance calculations.

## Weather and the law

Every regime makes the pilot in command responsible for getting the weather before flight: CAR 602.72
(Canada), 14 CFR 91.103 (US), SERA and Air Ops NCO.OP.135 / CAT.OP.MPA (UK and EU). Flying VFR legally
also depends on the minima in `airspace-navigation.md`.

## Common questions

- **What does "ceiling" mean?** The height of the lowest broken or overcast layer, or vertical
  visibility into an obscuration. Few and scattered layers are not ceilings.
- **Why do METAR winds differ from the tower's?** METAR is true, tower and ATIS are magnetic (in
  Montreal, about 14° apart).
- **Is a 30% chance of thunderstorms okay?** The TAF says storms are credible in that window; plan for
  them or avoid the window.
- **Can I fly through light snow?** Snow can reduce visibility quickly, and wet snow can stick and
  freeze. Check freezing levels, PIREPs and the AFM limits for icing.

Related files: `airspace-navigation.md`, `flight-operations.md`, `aerodynamics-performance.md`,
`emergencies-safety.md`, `documents-photos.md` (reading weather screenshots), `passengers-travel.md`
(turbulence for passengers).
