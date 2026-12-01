# VINs, live data and logs

Last checked: December 2026. The VIN tells you exactly which vehicle you're dealing with; live
data and logs tell you what it's doing. Both beat guessing.

## The VIN

A 17-character Vehicle Identification Number on every road vehicle built from 1981. It uses
letters and digits but **never I, O or Q** (so they can't be confused with 1 and 0).

| Characters | Meaning |
|---|---|
| 1 to 3 | **World manufacturer identifier (WMI)**: the first character is the region or country, then the maker |
| 4 to 8 | **Vehicle descriptor**: model, body, engine, restraint system and more, in the maker's own code |
| 9 | **Check digit**, calculated from the other characters; required in North America, often a filler (like Z) elsewhere |
| 10 | **Model year** code (repeats every 30 years: A was 1980 and 2010) |
| 11 | **Plant** where it was built |
| 12 to 17 | **Serial number** |

**Where to find it**: the driver's side of the dashboard, seen through the windshield; the
driver's door jamb label; registration and insurance papers; the title; often on the engine and
frame. All of them should match. A mismatch, a damaged plate or signs of tampering on a used car
are a reason to walk away and report it (`buying-selling.md`).

### The VIN script

```
python scripts/vin_decode.py <VIN> [more VINs ...] [--online] [--json]
```

- **Offline**: checks the format, the check digit, the model year, the region and (from a partial
  table) the maker. A wrong check digit on a North American VIN means a typo or an altered VIN.
- **`--online`**: also asks NHTSA's free vPIC decoder for make, model, trim, engine, body,
  transmission and plant. It sends the VIN to NHTSA, and works best for vehicles sold in North
  America. Say so before using it, and don't run it on a VIN the person hasn't shared for that
  purpose.

When the person shares a VIN and code execution is available, run the script before guessing the
year. **Offline it gives the maker, the model year and the region, not the model, trim or engine**:
say so, and offer the `--online` lookup (ask first, since it sends the VIN to NHTSA) or ask them
for the model and engine. A valid check digit only means the VIN is well formed, not that it's a
real, clean vehicle. Without code execution, read the model year and region from the table above.

## Recalls and service bulletins by VIN or model

| Country | Where |
|---|---|
| US | NHTSA recall lookup by VIN (nhtsa.gov/recalls); NHTSA also hosts manufacturers' technical service bulletins by make, model and year |
| Canada | Transport Canada's Motor Vehicle Safety Recalls Database (by make, model and year), and the maker's own recall lookup by VIN |
| UK | the DVSA vehicle recall checker (by make, model and year) and the maker's lookup by VIN |
| EU | the maker's lookup by VIN, national authorities, and the EU Safety Gate for serious risks |

Open recalls are repaired free by the maker's dealers.

## Live data: what normal looks like

Values vary by vehicle; these are typical for a warm petrol engine at idle unless stated. Always
compare with the service information or a known-good vehicle.

| Reading | Typical | What off-normal suggests |
|---|---|---|
| Coolant temperature | about 85 to 105 °C (185 to 220 °F) once warm | stays low: thermostat stuck open; high: cooling fault |
| Short-term fuel trim (STFT) | swings around 0, within about ±10% | |
| Long-term fuel trim (LTFT) | within about ±10% | positive (adding fuel) at idle that improves with revs: vacuum leak; positive everywhere: fuel delivery or MAF reading low; negative: leaking injector, high fuel pressure, MAF reading high |
| Upstream O2 (narrowband) | switching quickly between about 0.1 and 0.9 V | slow or stuck: sensor or mixture problem |
| Air-fuel ratio sensor (wideband) | lambda around 1.0 | |
| Downstream O2 | fairly steady, around 0.5 to 0.7 V with a working catalyst | copies the upstream switching: catalyst efficiency low (P0420) |
| MAF airflow at idle | roughly the engine size in litres, in grams per second (a 2.0 L engine about 2 to 3 g/s): a rule of thumb | far off: dirty or failing MAF, intake leak |
| Battery and charging voltage | about 12.4 to 12.7 V engine off and rested; about 13.5 to 14.7 V running (some smart charging systems vary) | |
| Engine load at idle | roughly 15 to 35% depending on design | |
| Misfire counters (Mode 6 or per cylinder) | zero or very low | one cylinder climbing: swap the coil or plug to see if it follows |

**Fuel trims are the single most useful petrol diagnostic.** Add short and long term: a total
beyond about ±10% points to a problem, beyond ±25% usually sets a lean or rich code.

## Logs and recordings

Many scan tools and OBD apps record live data to CSV. When someone shares a log:
1. Check what was recorded (the columns) and the sample rate.
2. Plot or tabulate the key values against RPM, speed and time.
3. Look for the moment the problem happens (a misfire count jump, a voltage dip, a trim swing,
   a temperature climb) and what else changed at the same time.
4. Compare with the normal values above and the service information.

With code execution, read the CSV and give a short table and the two or three findings that
matter, then the next test.

## Data privacy

A VIN identifies a specific vehicle and, through registries, sometimes its owner. Don't post
someone's VIN publicly, and only send it to an online service when the person agrees. Modern
cars also collect driving and location data; owners can usually see and limit what's shared in
the vehicle's settings and the maker's app.
