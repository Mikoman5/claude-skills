# Aircraft maintenance: inspections, airworthiness, records and who may sign

Last checked: December 2026. How maintenance is organised and controlled in Canada, the United
States, the United Kingdom and the European Union: inspection programs, airworthiness directives,
service bulletins, the MEL and deferred defects, maintenance records and the exact things each
person may sign, maintenance organisations, CAMOs, and what an owner may do personally. It explains
the system; the aircraft's approved maintenance data, its maintenance program and the regulator's
current rule always win, and only the right licence holder may sign for maintenance.

For licences, see `maintenance-licences.md`. For hands-on trade practice, see
`airframes-structures.md`, `powerplants.md` and `systems-avionics.md`.

## Key ideas

- **Airworthy** has two parts in every system: the aircraft **conforms to its type design** (as
  certificated, plus approved changes) and is **in a condition for safe operation**. An aircraft can
  look perfect and still be unairworthy because an AD is overdue or a modification was never approved.
- **Maintenance** = inspection, overhaul, repair, preservation, replacement of parts, modification.
  **Preventive maintenance** or **elementary work** = the small list of simple tasks some non-licensed
  people may do.
- **Return to service / maintenance release / certificate of release to service (CRS)**: the
  signature that says the work was done properly to approved data and the aircraft (or that work) is
  fit for flight. Without it, the aircraft can't legally fly after maintenance.
- **Approved data**: the type certificate holder's manuals (AMM, SRM, CMM), ADs, approved STCs,
  repairs approved by the authority or a delegate. **Acceptable data**: methods like FAA AC 43.13-1B
  for minor work where no manufacturer data exists.
- **The owner (or operator) is responsible for airworthiness** in all four systems: 14 CFR 91.403,
  CAR 605.84 and 605.86 in Canada, ML.A.201 and M.A.201 in the UK and EU. A mechanic certifies the
  work; the owner must make sure the aircraft is maintained and inspected and the paperwork exists.

## Inspection programs

### Light aircraft

| | Canada | United States | UK and EU |
|---|---|---|---|
| Private (non-commercial) | Maintenance schedule under CAR 605.86; for small aircraft usually **Standard 625 Appendix B**: inspection every 12 months, plus Appendix C out-of-phase items | **Annual inspection** every 12 calendar months (14 CFR 91.409(a)), signed by an IA | Aircraft maintenance program (AMP) under **Part-ML** (ML.A.302), often based on the manufacturer's program or the **minimum inspection program**; **airworthiness review** each year for the ARC |
| Hire, flight training | Appendix B at **100-hour** intervals, plus annual | **100-hour inspection** (91.409(b)) when carrying people for hire or giving flight instruction in an aircraft the instructor provides; may be overflown by up to 10 hours to reach a place to do it, with the excess deducted from the next interval | AMP per operator; Part-ML for many training and non-complex aircraft; Part-M and a CAMO for commercial air transport |
| Alternatives | Operator approved schedules (Appendix D) | **Progressive inspection** (91.409(d)) split into phases | Phased AMP items |
| Annual paperwork | **Annual Airworthiness Information Report (AAIR)** to TC (CAR 501.01) | None filed; the logbook entry is the record | **Airworthiness Review Certificate (ARC)**, valid **1 year**, issued by a CAMO, CAO or an appropriately licensed independent person for Part-ML aircraft |

### Large and turbine aircraft

- **US:** large and turbine multi-engine aircraft under Part 91 follow an inspection program chosen
  under 91.409(e) and (f) (often the manufacturer's). Airlines use a **Continuous Airworthiness
  Maintenance Program (CAMP)** under Part 121 or 135, with Required Inspection Items (RII) that need
  a second, independent inspector.
- **Canada:** an operator's maintenance schedule approved by TC (Standard 625 Appendix D); air
  operators keep a maintenance control manual (CAR 706).
- **UK and EU:** an approved AMP managed by a **CAMO** (Part-CAMO), work done by a **Part-145**
  organisation.
- **Check names:** airline programs are built from the **Maintenance Review Board Report (MRBR)** and
  the manufacturer's Maintenance Planning Document (MPD), using the MSG-3 analysis method. Tasks are
  grouped into checks. Typical names: **transit and daily** checks, **weekly**, **A-check** (roughly
  every few hundred flight hours or a couple of months), **C-check** (heavy, every couple of years),
  and the old **D-check** or heavy maintenance visit. Modern programs use task-level intervals, so
  "A" and "C" are packaging, and intervals vary by type and operator. Read the operator's program,
  not a generic number.

### Out-of-phase items to remember (light aircraft)

| Item | Canada (Standard 625 App. C) | US |
|---|---|---|
| Altimeter, static system, altitude reporting | Every **24 months** for IFR, or VFR in Class B/C or transponder airspace | Every **24 calendar months** for IFR in controlled airspace (91.411) |
| Transponder | Every **24 months** (Standard 571 Appendix F) | Every **24 calendar months** (91.413) |
| ELT | 406/121.5 ELT: operational test every 12 months, performance test every 24 months; batteries at the maker's interval | Inspection every 12 calendar months; battery replaced at 50% of useful life or after 1 cumulative hour of use (91.207) |
| Magnetic compass | Calibrated with a dated correction card at least every **12 months** | No fixed interval; swing after changes that affect it |
| Variable-pitch propeller overhaul | Maker's interval or **10 years**, whichever first (defaults if no maker interval: 2,000 h turbine and double-acting piston, 1,500 h single-acting piston) | Maker's recommendation; mandatory only if in an AD or the airworthiness limitations |
| Fixed-pitch propeller | Removed and inspected at least every **5 years** | Per maker |
| Engine TBO (private, piston) | **No hard-time limit** for private small piston engines | Not mandatory for Part 91 unless an AD or limitation requires it |

## Airworthiness directives and service bulletins

| | Canada | US | UK | EU |
|---|---|---|---|---|
| AD rule | CAR 521 Division X; Standard 625 Appendix H; compliance required by CAR 605.84 | 14 CFR Part 39 | UK CAA ADs plus adopted state-of-design ADs | EASA ADs (and state-of-design ADs adopted automatically) |
| Where to search | TC's CAWIS database | FAA Dynamic Regulatory System (DRS) | CAA site | EASA AD Publishing Tool (ad.easa.europa.eu) |

- **ADs are mandatory.** An AD applies to the aircraft, engine, propeller or appliance by serial number
  and configuration. **Recurring** ADs must be tracked. An **alternative method of compliance (AMOC)**
  needs the issuing authority's approval.
- **Foreign ADs:** an aircraft must comply with ADs from the state of design for its products. Canada,
  the UK and EASA adopt them; a US-registered aircraft must comply with FAA ADs, which usually mirror
  the state of design's.
- **Service bulletins** (SBs) are the manufacturer's recommendations. Not mandatory for private
  operators unless an AD requires them, they're part of the airworthiness limitations, or the
  operator's approved program or the authority makes them so. Commercial operators often must
  evaluate them. "Mandatory" in the SB's own title doesn't make it law.
- **AD status list:** every aircraft's records need one: AD number, applicability, method of
  compliance, date and hours done, next due if recurring, and who signed. An AD not applicable
  "by serial number" should still be noted as such.

## The MEL, deferrals and flying with something broken

- **Minimum Equipment List (MEL):** an operator's approved list, built from the manufacturer's
  **Master MEL (MMEL)**, of items that may be inoperative for dispatch, with conditions: placard, (M)
  maintenance procedures and (O) operational procedures. Rectification categories in the MMEL format:
  **A** as specified in the item, **B** 3 consecutive calendar days, **C** 10 days, **D** 120 days
  (excluding the day of discovery). Rules: CAR 605.07 (Canada), 14 CFR 91.213, 121.628 and 135.179
  (US), ORO.MLR.105 under EU and UK Air Ops.
- **Without an MEL** (most private light aircraft in the US): 91.213(d) lets you fly with an item
  inoperative if it isn't required by the type design, the equipment list, the kinds of operation
  list, a rule or an AD, and it's removed or deactivated and placarded, with the deactivation recorded
  by a mechanic if it's maintenance. Canada: CAR 605.08 and related rules; UK and EU: NCO.GEN and
  the aircraft's equipment requirements. When in doubt, it's grounded.
- **Deferred defects** must be recorded in the journey log or tech log, with the authority for the
  deferral, the due date, and the placard. A defect that affects airworthiness and isn't covered by an
  MEL or approved deferral grounds the aircraft until fixed or a special flight permit is issued.
- **Ferry permits:** Canada special flight permit (CAR 507), US special flight permit (21.197),
  EU/UK permit to fly (Part 21 Subpart P). Don't fly a damaged aircraft to the shop without one.

## Who may sign what

| Task | Canada | United States | UK and EU |
|---|---|---|---|
| Owner or pilot tasks | **Elementary work** listed in Standard 625 Appendix A (closed list); needs no maintenance release, but a signed record entry (CAR 571.03) | **Preventive maintenance** listed in Part 43 Appendix A(c), by a certificated pilot who owns or operates the aircraft, not used under Part 121, 129 or 135 (limited exceptions) (43.3(g)); the pilot signs the record and returns it to service | **Pilot-owner maintenance** under ML.A.803 and Part-ML Appendix II (or M.A.803 for Part-M aircraft) on non-complex aircraft not used commercially; the pilot-owner issues the CRS |
| General maintenance, minor repairs and modifications | AME with the right rating signs the **maintenance release** (CAR 571.10), or a person with AMO signing authority | A&P within the rating (43.3, 43.7), repair station, or the air carrier's authorised people | Part-66 certifying staff (B1, B2, B2L, B3, L within scope) as independent certifying staff for Part-ML aircraft, or under a Part-145, CAO authorisation; category A for listed simple tasks only |
| Major repairs and modifications | Approved data required (CAR 571.06); AME or AMO signs; modification record kept | A&P does the work; an **IA** or repair station approves return to service on **FAA Form 337**, with approved data or a field approval | Approved change or repair (EASA or the authority, a design organisation, or standard changes/repairs in CS-STAN for light aircraft); released by certifying staff |
| Annual or periodic inspection | AME (M1/M2) signs the inspection and release | **Annual: IA only** (or a repair station or manufacturer with that privilege); **100-hour: any A&P** | Inspections per AMP, released by certifying staff; airworthiness review and ARC by authorised staff |
| Base check of a large aircraft | AMO with appropriately type-rated AMEs | Repair station or air carrier | **Category C** licence holder releases the aircraft after the check, on B1/B2 task releases |
| Amateur-built | Owner may do the work and sign the release (CAR 571.02, 571.10) | Annual **condition inspection** by the builder-repairman (65.104) or an A&P | National rules; in the UK, **LAA inspectors** for permit aircraft |
| Owner-maintenance class (Canada only) | Owner who is a licensed pilot may release maintenance on a **special C of A, owner-maintenance** aircraft | n/a | n/a |

**Independent inspections:** a second qualified person checks any disturbed flight or engine control
system before release: under CAR 571.10 in Canada, 145.A.48 in Part-145, ML rules in the UK and EU,
and RII in US air carrier programs. Good practice everywhere, even where not written for a private
aircraft.

## Maintenance record entries

**US annual with unairworthy items, owner won't fix them**: the inspector signs the annual as
inspected and found not airworthy and gives the owner a signed, dated list of discrepancies,
including any AD not complied with (14 CFR 43.11(b)). The annual is complete; the aircraft may not
fly until the items are fixed. Any appropriately rated mechanic may then correct them and return
the aircraft to service, without a new annual (AC 43-9C). An open AD grounds the aircraft; a
special flight permit (ferry permit) is possible only if the AD allows it. Never record an AD as
complied with when it isn't.

A record entry is legal evidence. Write it so a stranger five years from now knows exactly what
was done and to what data.

| Element | Canada (maintenance release, CAR 571.10) | US (14 CFR 43.9, 43.11) | UK/EU (CRS, 145.A.50, ML.A.802) |
|---|---|---|---|
| What was done | Description of the work and reference to the data used | Description (or reference to acceptable data) | Work performed, data reference |
| When and on what | Date, aircraft and component identification, total time | Date completed; for inspections, total time in service | Date, aircraft identification, work order or task card reference |
| Who | Signature and licence number or AMO authority, AMO number | Signature, certificate number and kind of certificate; name of performer if different from the approver | Signature and authorisation reference; organisation approval reference |
| Statement | The release statement required by CAR 571.10 (the described maintenance was done in accordance with the applicable airworthiness requirements) | Inspections: the 43.11 statement that the aircraft was inspected under the named inspection and found airworthy, or that a list of discrepancies was given to the owner | The CRS statement that the work was done to the applicable requirements and the aircraft is ready for release |

**Worked example (US 100-hour, wording style):** "Date, tach 2,451.3, total time 4,892.7. Performed
100-hour inspection per [manufacturer's] inspection checklist. Complied with AD list attached. I
certify that this aircraft has been inspected in accordance with a 100-hour inspection and was
determined to be in airworthy condition. [signature], A&P [number]." For discrepancies the owner
won't fix, the entry instead says the aircraft was found not airworthy and a dated list was given to
the owner (43.11(b)).

**Good habits:**
- Reference the manual, revision and figure ("AMM 32-42-01 Rev 45"), torque values used, part
  numbers and serials on and off, and the release certificate for each new part (FAA Form 8130-3,
  EASA Form 1, TC Form One, UK CAA Form 1).
- Never pre-sign, never sign for work you didn't do or supervise, never use correction fluid. Strike
  through with a single line, initial and date.
- **Records to keep:** journey log and technical records in Canada (CAR 605.92 to 605.96); US 91.417
  (inspection records until superseded or one year; total time, life-limited part status, time since
  overhaul, inspection status, AD status and Form 337s carried with the aircraft); UK and EU
  ML.A.305 and M.A.305 (continuing airworthiness records, generally kept for the life of components
  and for set periods after the aircraft is withdrawn).
- **Form 337:** one copy to the owner, one to the FAA within 48 hours of approval (Part 43
  Appendix B).
- **Weight and balance** must be updated after any change to installed equipment; see
  `airframes-structures.md`.

## Organisations

| Function | Canada | US | UK and EU |
|---|---|---|---|
| Maintenance organisation | **AMO** (CAR 573) with a Maintenance Policy Manual (MPM) | **Part 145 repair station** with a repair station manual and ratings | **Part-145** (large aircraft and commercial), **Part-CAO** (light, combined maintenance and airworthiness) |
| Airworthiness management | Air operator's maintenance control system (CAR 706) | Air carrier's CAMP and CASS (continuing analysis and surveillance) | **Part-CAMO** (required for commercial air transport and complex aircraft) |
| Training school | ATO for AME training (Standard 566) | **Part 147** school | **Part-147** organisation |
| Safety management | SMS for AMOs serving air operators | SMS required for Part 121 carriers; extended to more certificate holders by rule in 2024 | Management system with safety risk management in Part-145 and Part-CAMO |

**Quality system essentials:** tool calibration control, shelf-life and parts receiving inspection
(bogus and unapproved parts are a real risk: check paperwork against the part, trace to a source),
training records, internal audits, occurrence reporting (Canada CADORS and service difficulty
reports; US SDRs under 14 CFR 121.703 and 135.415 and voluntary reports; mandatory occurrence
reporting under Regulation (EU) 376/2014 and the UK equivalent).

## A working method for a maintenance task

1. **Read the paperwork first:** the snag or work order, the tech log history (is this a repeat
   defect?), the MEL status, applicable ADs and SBs.
2. **Get the current data:** AMM task, IPC part numbers with effectivity, wiring diagrams, SRM.
   Check the revision is current.
3. **Plan:** tools, calibrated equipment, parts with release certificates, access panels, safety
   (jacking, electrical power, hydraulic pressure, fuel, oxygen, ejection or emergency slides on large
   aircraft).
4. **Do the work step by step,** recording as you go, using task cards for long jobs. If interrupted,
   mark where you stopped; shift handover is where errors live.
5. **Test** per the manual: operational or functional test, leak check, duplicate inspection.
6. **Close up:** FOD and tool check (count tools), panels secured, placards.
7. **Record and release** only when everything is complete and checked.

## For owners

- Keep originals of logbooks and records somewhere safe, with scans. Missing records cut the value
  of an aircraft sharply (see `aircraft-ownership.md`).
- Agree on a written work order and estimate before work; ask to be called before the shop exceeds
  it.
- Ask for the AD status list and the next-due list (inspections, out-of-phase items, life limits)
  after every annual.
- Doing your own elementary or preventive work is legal and saves money, but learn it under an AME
  or A&P first, use the right data and torque values, and write the entry properly.

Related files: `maintenance-licences.md`, `aircraft-ownership.md`, `aviation-business.md`,
`documents-photos.md`, `regulations-law.md`.
