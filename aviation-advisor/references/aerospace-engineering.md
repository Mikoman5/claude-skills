# Aerospace engineering: design, certification, safety assessment, delegations, careers

Last checked: December 2026. How aircraft are designed and certified, the airworthiness codes (Part 23,
25, 27, 29, 33, 35 and their CS equivalents), loads and structures, propulsion, system safety (ARP4754,
ARP4761), software and electronic hardware assurance (DO-178C, DO-254), delegated engineers and
organisations, modifications and STCs, and how to build a career. This is orientation, not a
certification plan or compliance finding. **Only the authority (or a person or organisation it has
delegated) can find compliance or approve design data**, and the current text of the rule, the
certification basis on the type certificate data sheet, and the authority's guidance win over anything
summarised here.

## The design process in one page

| Phase | What happens | Typical outputs |
|---|---|---|
| Requirements | Market, mission, operator and regulatory requirements; top-level aircraft functions | Requirements document, concept of operations |
| Conceptual design | Sizing (weight, wing area, thrust or power), configuration trade studies | Constraint diagram, first weight estimate, three-view |
| Preliminary design | Aerodynamics, loads, structural layout, systems architecture, preliminary safety assessment | Loft, preliminary FHA/PSSA, supplier selection |
| Detailed design | Every part drawn and analysed; stress reports; system specifications | Drawings, stress and fatigue reports, ICDs (interface control documents) |
| Certification planning | Agree the certification basis and means of compliance with the authority | Certification plan (FAA "PSCP" and project-specific plans; EASA certification programme) |
| Test and compliance | Coupon to full-scale structural tests, iron bird, ground and flight tests, compliance reports | Test reports, compliance checklist, conformity inspections |
| Type certification | Authority issues the type certificate (TC) and TC data sheet | TC, TCDS, approved AFM, ICA (instructions for continued airworthiness) |
| Production and continued airworthiness | Production approval, service bulletins, ADs, in-service fixes | PC/POA, SBs, occurrence reporting, design changes |

Design is iterative: weight growth is the classic enemy, and a change late in the programme ripples into
loads, structure, systems and certification.

## Who certifies what

| | Design rules (airworthiness codes) | Procedure rule (how approvals are issued) |
|---|---|---|
| **US (FAA)** | 14 CFR Part 23 (normal category aeroplanes), 25 (transport aeroplanes), 27 (normal rotorcraft), 29 (transport rotorcraft), 31 (manned balloons), 33 (engines), 35 (propellers), plus Part 26 (continued airworthiness and safety improvements) | 14 CFR Part 21 (type, supplemental type and production certificates, PMA, TSO authorisation); Part 183 (designees and ODA) |
| **Canada (TCCA)** | Airworthiness Manual chapters 523, 525, 527, 529, 533 (engines), 535 (propellers), and others, which largely mirror the FAA parts | CAR Part V, notably CAR 521 (approval of the type design or a change to it); delegation under section 4.3 of the Aeronautics Act and Airworthiness Manual Chapter 505 |
| **EU (EASA)** | Certification Specifications: CS-23, CS-25, CS-27, CS-29, CS-E (engines), CS-P (propellers), CS-VLA, CS-22 (sailplanes), CS-LSA, CS-ETSO, CS-26 | Commission Regulation (EU) No 748/2012, Annex I (Part 21); Part 21 Light for simpler aircraft (Delegated Regulation (EU) 2022/1358) |
| **UK (CAA)** | UK CS (the EASA specifications as they stood at the end of 2020, with later UK amendments) | UK Part 21 (retained 748/2012 as amended) |

**Bilateral agreements** (for example the FAA-TCCA, FAA-EASA and EASA-TCCA agreements and their technical
implementation procedures) let one authority validate another's certificate without repeating all the
work. The state of design certifies; the importing authority validates.

### Normal and transport categories at a glance

| Code | Scope (US wording) |
|---|---|
| **Part 23** | Normal category aeroplanes with a passenger seating configuration of 19 or less and a maximum certificated takeoff weight of 19,000 lb or less (14 CFR 23.2005). Since Amendment 23-64 (2017) it is **performance-based**: the rule states safety objectives, and **accepted means of compliance** (mostly ASTM F44 consensus standards such as F3264) give the detailed method. Certification levels 1 to 4 by passenger seats (0-1, 2-6, 7-9, 10-19) and low or high speed (VNO/VMO 250 KCAS and MMO 0.6 as the boundary). CS-23 Amendment 5 made the same change in Europe |
| **Part 25** | Transport category aeroplanes: airliners and most business jets. Prescriptive, detailed rules with advisory circulars (FAA ACs) and AMC (EASA acceptable means of compliance) |
| **Part 27** | Normal category rotorcraft, maximum weight 7,000 lb or less and nine or fewer passenger seats (14 CFR 27.1) |
| **Part 29** | Transport category rotorcraft (above Part 27 limits; Category A and B) |
| **Part 33 / CS-E** | Aircraft engines: endurance runs, blade containment, bird and water ingestion, overtemperature, and more |
| **Part 35 / CS-P** | Propellers |

**Powered-lift and eVTOL** aircraft are certified as special classes (14 CFR 21.17(b) in the US, EASA SC-VTOL
special condition, TCCA work in progress). See `helicopters-other.md`.

## Loads and structures engineering

- **Limit load**: the largest load expected in service. **Ultimate load** = limit load × **1.5** factor of
  safety (14 CFR 25.303 and equivalents). The structure must carry limit load without detrimental
  permanent deformation and ultimate load without failure for at least 3 seconds (static tests).
- **Flight loads**: the **V-n diagram** (manoeuvring envelope) and gust loads. Transport aeroplanes:
  positive limit manoeuvring load factor 2.1 + 24,000/(W + 10,000), at least 2.5 and no more than 3.8,
  and -1.0 negative up to VC (14 CFR 25.337). Gusts: discrete tuned gusts and continuous turbulence
  (25.341). See `aerodynamics-performance.md` for light-aircraft categories.
- **Ground loads**: landing (sink rates), taxi, braking, towing, jacking.
- **Fatigue and damage tolerance**: transport structure must be shown to tolerate damage from fatigue,
  corrosion and accidents until it is found by scheduled inspection (14 CFR 25.571). This drives
  inspection thresholds and intervals in the maintenance programme. **Widespread fatigue damage** and the
  **limit of validity** (14 CFR 26.21, 25.571) cap the life of the maintenance programme.
- **Aeroelasticity**: flutter, divergence and control reversal must be shown not to occur within the
  envelope plus margins (25.629); flight flutter tests for new designs.
- **Bird strike, lightning, fire, crashworthiness** (seats tested dynamically to 16 g forward for
  transport seats per 25.562, emergency landing conditions in 25.561), and **HIRF** (high-intensity
  radiated fields).
- **Materials**: aluminium alloys (2024 for fatigue-critical lower wing skins, 7075/7050 for strength),
  titanium, steels, and carbon-fibre composites with their own rules for allowables, environmental
  knock-down, impact damage and bonded repairs (FAA AC 20-107B; EASA AMC 20-29). Practical repair and
  inspection is in `airframes-structures.md`.

Tools of the trade: finite element analysis (FEA), classical hand stress methods for joints and
stability, fatigue and crack-growth analysis, test pyramids from coupons to full-scale airframes.

## Propulsion engineering

- **Thermodynamics**: Brayton cycle for gas turbines; key parameters are overall pressure ratio, turbine
  inlet temperature and bypass ratio. Specific fuel consumption falls as bypass ratio rises, which is why
  modern turbofans have large fans and geared or open-rotor concepts are studied.
- **Certification (Part 33 / CS-E)**: block tests, fan-blade-out containment, bird ingestion (medium and
  large flocking birds), hail and rain ingestion, overspeed, low-cycle fatigue lives of rotating parts
  (critical parts with published life limits), and operability (stall and surge margin).
- **Installation** is certified with the aircraft (Part 25 Subpart E): fire zones, inlet distortion,
  thrust reversers, fuel and oil systems, ETOPS/EDTO for long overwater twins.
- **Emerging**: SAF compatibility (up to 50% blends under ASTM D7566 today, work toward 100%), hybrid
  electric and hydrogen. See `powerplants.md` and `military-space.md`.

## System safety: ARP4754 and ARP4761

Aircraft systems are designed so the **probability of a failure condition is inversely related to its
severity** (14 CFR 25.1309, CS 25.1309 and their advisory material; 23.2510 for Part 23).

| Failure condition | Effect | Typical quantitative objective (transport, per flight hour) | Development assurance level |
|---|---|---|---|
| Catastrophic | Prevents continued safe flight and landing (usually loss of aircraft) | Extremely improbable, < 1 × 10⁻⁹; and no single failure may cause it | DAL A |
| Hazardous | Large reduction in safety margins, serious or fatal injury to a few occupants, crew can't be relied on to perform tasks accurately | Extremely remote, < 1 × 10⁻⁷ | DAL B |
| Major | Significant reduction in margins, crew workload up, possible injuries | Remote, < 1 × 10⁻⁵ | DAL C |
| Minor | Slight reduction in margins | Probable allowed | DAL D |
| No safety effect | None | None | DAL E |

Part 23 uses lower targets that depend on aircraft class (see the Part 23 system safety means of
compliance, ASTM F3230, and FAA AC 23.1309-1E for legacy designs).

**The process** (SAE ARP4754B, "Guidelines for Development of Civil Aircraft and Systems", and SAE
ARP4761A, "Guidelines for Conducting the Safety Assessment Process", both revised in 2023; regulators
recognise specific revisions through their advisory material, so check which one your authority accepts):
1. **FHA** (functional hazard assessment): list the aircraft and system functions and how bad losing or
   corrupting each one would be.
2. **PSSA** (preliminary system safety assessment): design the architecture to meet the targets;
   allocate DALs; fault tree analysis.
3. **SSA** (system safety assessment): show the built system meets them, with FMEA (failure modes and
   effects analysis), FTA, and **CCA** (common cause analysis: zonal safety analysis, particular risks
   such as rotor burst and fire, common mode analysis).
4. Requirements validation and implementation verification, configuration management, process assurance.

## Software and electronic hardware

| Standard | Covers | Notes |
|---|---|---|
| **RTCA DO-178C / EUROCAE ED-12C** (2011) | Airborne software | Objectives scale with software level A to E (A has the most, including MC/DC structural coverage). Supplements: DO-330 tool qualification, DO-331 model-based, DO-332 object-oriented, DO-333 formal methods. Recognised by FAA AC 20-115 (current revision) and EASA AMC 20-115 |
| **RTCA DO-254 / ED-80** (2000) | Complex airborne electronic hardware (FPGAs, ASICs) | FAA AC 20-152A; EASA AMC 20-152A |
| **RTCA DO-160 / ED-14** | Environmental testing of equipment (temperature, vibration, lightning, HIRF, power quality) | Check the revision called up by the TSO or certification basis |
| **DO-200B** | Aeronautical data processing (navigation databases) | |
| **DO-326A / ED-202A** family | Aircraft cybersecurity | Required through special conditions and newer rules |

Common pitfalls: requirements that aren't testable, missing traceability, late discovery of
dead code, and tools used to automate verification without qualification.

## Delegations: engineers who act for the authority

| Country | Individuals | Organisations |
|---|---|---|
| **US** | **DER** (Designated Engineering Representative: approves or recommends approval of engineering data in their specialty), **DAR** (Designated Airworthiness Representative: airworthiness certificates, conformity), **DMIR** (manufacturing inspection). All under 14 CFR Part 183 | **ODA** (Organization Designation Authorization, Part 183 Subpart D): type certification, STCs, major repairs and alterations data within its procedures manual |
| **Canada** | **DAR** (Design Approval Representative), with specialties (structures, systems, propulsion, flight test, etc.), delegated under section 4.3 of the Aeronautics Act and Airworthiness Manual Chapter 505 (Delegation of Authority) | **DAO** (Design Approval Organization) and **AEO** (Airworthiness Engineering Organization), under the same chapter |
| **EU** | No individual delegates; EASA works through organisations | **DOA** (Design Organisation Approval, Part 21 Subpart J): privileges to classify changes and repairs, approve minor changes and some major repairs, issue information. Simpler aircraft may use alternative procedures to DOA (ADOA) |
| **UK** | As EU, under UK Part 21 | UK DOA (Subpart J) and production organisation approval (POA, Subpart G) |

Becoming a DER or Canadian DAR takes years of relevant engineering experience in the specialty, a sponsor
or employer need, and acceptance by the authority. Check FAA Order 8100.8 (designee management) and the
TCCA delegation pages for current requirements.

## Changes, repairs and STCs

- **Minor vs major change**: a minor change has no appreciable effect on weight, balance, structural
  strength, reliability, operational characteristics or other airworthiness factors (14 CFR 21.93; EASA
  21.A.91). Classification matters: it decides who can approve it.
- **Supplemental Type Certificate (STC)**: approval of a major change to someone else's type design
  (14 CFR Part 21 Subpart E; EASA Part 21 Subpart E; Canada CAR 521 Division V). An STC holder must
  supply ICA and manage continued airworthiness of the change.
- **Field approvals and Form 337** (US): a major repair or alteration on one aircraft can be approved
  with FAA Form 337 using approved data, or with a field approval where data doesn't exist. Canada uses
  approved data and the repair design approval process under CAR 521; EASA uses DOA-approved repair
  designs or EASA approval. See `aircraft-maintenance.md`.
- **Parts**: PMA (Parts Manufacturer Approval, 14 CFR Part 21 Subpart K), TSO/ETSO authorisations, and
  standard parts. Counterfeit and unapproved parts are a serious safety and legal problem.
- **ADs** (airworthiness directives) mandate fixes; engineers design the alternative methods of
  compliance (AMOCs) that the authority can approve.

## Degrees and professional status

| Route | Canada | US | UK | EU |
|---|---|---|---|---|
| Engineering degree | Accredited by the Canadian Engineering Accreditation Board (CEAB) | ABET-accredited | Accredited by the Engineering Council via the RAeS or IMechE | National degrees; EUR-ACE label for accredited programmes |
| Licence or title | **P.Eng.** from the provincial regulator. **In Quebec**, "ingénieur" is a reserved title and practice under the Ordre des ingénieurs du Québec (OIQ), with French-language proficiency required by the Charter of the French Language for professional orders | **PE** licence is optional for most aerospace jobs (industrial exemption); needed for some public-facing work | **CEng** (Chartered Engineer) or IEng through the Engineering Council and a licensed institution (RAeS, IMechE, IET) | Regulated in some states (for example Italy, Portugal, Spain); check the national body |
| Technician route | College DEC in aerospace engineering technology; in Quebec the **École nationale d'aérotechnique** (ENA, Saint-Hubert, part of Cégep Édouard-Montpetit) teaches in French | Associate degrees; A&P route for maintenance | HNC/HND, degree apprenticeships | Vocational and dual systems (Germany) |

**Useful specialities**: aerodynamics and CFD, loads and dynamics, stress and fatigue, composites,
propulsion, avionics and systems, flight controls, software and DO-178C verification, system safety,
certification and airworthiness, flight test, manufacturing and quality, MRO engineering (supporting
airlines and maintenance shops).

**Quebec** is one of the world's main aerospace clusters, centred on Greater Montreal, with aircraft,
engine, simulator, helicopter, landing gear and avionics makers and many suppliers. Universities with
aerospace programmes include Polytechnique Montréal, ÉTS, McGill and Concordia; the industry association
Aéro Montréal publishes cluster and workforce information. Much engineering work happens in both French
and English; French is generally expected in Quebec workplaces under the Charter of the French Language.

## Pay (sources and years)

| Where | Figure | Source |
|---|---|---|
| US | Median **$134,960 per year**; lowest 10% under $86,700, highest 10% over $205,890 (May 2025). Employment projected to grow 8% from 2025 to 2035 | US Bureau of Labor Statistics, Occupational Outlook Handbook, aerospace engineers (bls.gov) |
| Canada | **$33.76 to $100.00 per hour, median $50.00** (2023-2024 Labour Force Survey) | Job Bank, aerospace engineers, NOC 21390 (jobbank.gc.ca) |
| Quebec | **$34.00 to $100.00 per hour, median $47.60** (2023-2024) | Same Job Bank page, Quebec |
| UK, EU | Check the Office for National Statistics ASHE tables (UK), Engineering Council or RAeS salary surveys, and national statistics offices; pay varies widely by country and sector | |

Entry pay is well below the median; certification, software and systems safety specialists are in steady
demand. Pay figures change yearly: re-check the source.

## Getting in

1. Pick a degree that is accredited; aerospace, mechanical or electrical engineering all lead in.
2. Get practical experience: co-op terms (common in Canada, for example at Polytechnique, ÉTS, Concordia),
   internships, and student design teams (SAE Aero Design, rocketry, UAV competitions).
3. Learn the certification side early: read 14 CFR Part 25 or CS-25 for your field, a few advisory
   circulars, and DO-178C or ARP4754B summaries.
4. Many airworthiness roles need citizenship or export-control eligibility (ITAR in the US, Controlled
   Goods Program in Canada).
5. Membership of the RAeS, AIAA or the Canadian Aeronautics and Space Institute (CASI) gives access to
   events, journals and mentoring.

Related files: `aerodynamics-performance.md`, `airframes-structures.md`, `powerplants.md`,
`systems-avionics.md`, `aircraft-maintenance.md`, `military-space.md`, `careers-overview.md`.
