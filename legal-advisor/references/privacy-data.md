# Privacy and data protection: PIPEDA, Quebec Law 25, US laws, GDPR, AI Act, recordings

Last checked: December 2026. Which privacy law applies, what businesses must do, people's rights
(access, correction, deletion) and how to use them, workplace monitoring, cameras and recording
calls, data breaches, and AI rules in Canada, the US, the UK and the EU. Privacy law is changing
quickly in all four places; regulators' sites (OPC, Commission d'accès à l'information, FTC and
state attorneys general, California Privacy Protection Agency, ICO, EDPB and national data
protection authorities) have the current guidance. Business compliance overview in
`business-law.md`; employment records in `employment-law.md`.

## Deadlines that matter

| Situation | Deadline (verify) |
|---|---|
| **Access request: answer due** | **Canada (PIPEDA)**: 30 days, extendable by 30 with notice. **Quebec**: 30 days. **Alberta PIPA**: 45 days; **BC PIPA**: 30 days (both extendable). **UK and EU**: **one month**, extendable by two more months for complex or numerous requests. **California (CCPA)**: 45 days, extendable by 45 |
| **Complaint to the regulator** | **PIPEDA**: no fixed limit, but complain promptly; to go to **Federal Court** after the OPC's report: **one year** from the report. **Quebec CAI**: request for review of a refused access request generally within **30 days** of the refusal. **UK**: since **19 June 2026**, complain to the organization first; the ICO generally expects complaints within 3 months of the last contact. **EU**: national authority rules |
| **Breach: notify the regulator** | **GDPR / UK GDPR**: within **72 hours** of becoming aware, if there's a risk to people. **PIPEDA**: "as soon as feasible" if there's a **real risk of significant harm**. **Quebec**: "promptly" to the **CAI** if there's a **risk of serious injury**. **US HIPAA**: individuals within **60 days**. **FTC Safeguards Rule** (non-bank financial institutions): FTC within **30 days** if 500+ consumers. State laws set their own (often 30 to 60 days) |
| **Breach records** | PIPEDA: keep a record of **every** breach for **24 months**. Quebec: keep a **register of confidentiality incidents** |

## Canada

### Which law applies

| Situation | Law |
|---|---|
| Private businesses in **commercial activity** (all provinces except where a provincial law applies), and **federally regulated** employers (banks, airlines, telecoms) for employee data | **PIPEDA** (*Personal Information Protection and Electronic Documents Act*) |
| Private sector in **Quebec** | *Act respecting the protection of personal information in the private sector*, as amended by **Law 25** |
| Private sector in **Alberta** and **BC** | Each province's *Personal Information Protection Act* (PIPA), covering employees too |
| **Health** information | Ontario *PHIPA*, Alberta *Health Information Act*, Quebec *Act respecting health and social services information* (in force 2024), and others |
| Government bodies | Federal *Privacy Act*; provincial access-to-information and privacy laws (`public-law-government.md`) |

**Reform**: Bill C-27 (which would have replaced PIPEDA with the *Consumer Privacy Protection Act*
and added an AI law) **died** when Parliament was prorogued in January 2025. A new bill, **C-36,
the *Protecting Privacy and Consumer Data Act***, was tabled on **June 15, 2026**: it would replace
PIPEDA's privacy part, create a new regulator with order-making and penalty powers, and add a
private right of action. It was still at **second reading** at last check. PIPEDA applies until a
replacement is passed and in force.

### PIPEDA basics

Ten fair information principles: accountability, identifying purposes, **consent** (meaningful,
with express consent for sensitive data), limiting collection, limiting use, disclosure and
retention, accuracy, safeguards, openness, **individual access**, and challenging compliance. The
**OPC** investigates and makes recommendations but can't fine; the Federal Court can award damages.
Breaches creating a real risk of significant harm must be reported to the OPC and the people
affected, and knowingly failing to report is an offence.

### Quebec Law 25

Phased in over three years:

| Date | Obligations |
|---|---|
| **September 22, 2022** | A **person in charge of the protection of personal information** (the CEO by default, can be delegated; title and contact details on the website); report **confidentiality incidents** presenting a risk of serious injury to the **CAI** and the people affected; keep an incident register |
| **September 22, 2023** | Governance **policies** published in plain language; **privacy impact assessments (PIAs)** before any IT project involving personal information and **before transferring personal information outside Quebec**; consent must be clear, free, informed, specific, separate for each purpose, and **express** for sensitive information; **privacy by default** (highest settings) for technological products; tell people when a decision about them is made **exclusively by automated processing**; disclose and allow opt-out of tracking, profiling and location features; **de-indexation** right; minors under 14 need parental consent |
| **September 22, 2024** | **Data portability**: right to get computerized personal information in a structured, commonly used technological format, and have it sent to someone else |

**Enforcement**: the CAI can impose **administrative monetary penalties** up to **$10 million or 2%**
of worldwide turnover; penal fines go up to **$25 million or 4%**. People can sue for damages, and
**punitive damages** of at least $1,000 are available for intentional or grossly negligent
infringement.

### Alberta and BC PIPA

Similar to PIPEDA, with **mandatory breach reporting** to the Alberta commissioner (since 2010) and
rules for employee information (reasonable collection without consent for managing the
relationship, with notice). BC added mandatory breach notification in its public-sector law; check
whether the private-sector law has followed.

## United States

There's **no general federal privacy law**. A patchwork applies:

| Law | Covers |
|---|---|
| **HIPAA** | Health plans, health care clearinghouses and providers who bill electronically, and their **business associates**. Doesn't cover health apps, fitness trackers or most employers' records unless they fall in those categories |
| **COPPA** | Websites and online services **directed to children under 13**, or with actual knowledge of collecting from them: verifiable parental consent. The **amended COPPA Rule** took effect June 23, 2025; most compliance was due **April 22, 2026** |
| **GLBA** | Financial institutions: privacy notices, opt-out of some sharing, the **Safeguards Rule** |
| **FCRA** | Consumer reports (credit, background checks): permissible purpose, **adverse action notices**, disputes |
| **FERPA**, **VPPA**, **TCPA** (calls and texts), **CAN-SPAM** | Education records, video rentals, robocalls and texts, commercial email |
| **FTC Act s. 5** | The FTC treats broken privacy promises and poor security as unfair or deceptive practices |

**State comprehensive privacy laws**: **California** (CCPA as amended by the CPRA, with its own
agency, the CPPA) led. About **20 states** had comprehensive laws in effect on January 1, 2026
(Indiana, Kentucky and Rhode Island started that day), and trackers counted **about 24 enacted by
late 2026** (counts differ; check the IAPP or a current tracker). Typical rights: know/access,
correct, delete, portability, and **opt out** of sale, targeted advertising and some profiling;
sensitive data often needs opt-in consent. Most apply only above thresholds (revenue or number of
consumers). California's applies to employees and B2B contacts too. Many states require honouring
**Global Privacy Control** browser signals.

**Biometrics**: **Illinois BIPA** requires written notice and a written release before collecting
fingerprints, face geometry and similar, and allows private lawsuits: **$1,000** per negligent and
**$5,000** per intentional or reckless violation. A **2024 amendment** made repeated scans of the
same person by the same method **one violation** per person. Texas and Washington have biometric
laws enforced by the state; several comprehensive laws treat biometrics as sensitive.

**Breach notification**: **every state** has a law; rules on what counts, timing and notifying the
attorney general differ. Public companies report material cyber incidents to the **SEC** within four
business days of deciding they're material.

## United Kingdom

**UK GDPR** (the retained EU GDPR) and the **Data Protection Act 2018**, amended by the **Data
(Use and Access) Act 2025** (Royal Assent 19 June 2025). Most of its data protection changes came
into force on **5 February 2026**, including a list of **recognised legitimate interests** that
don't need a balancing test, wider permission for automated decision-making with safeguards,
clarification that organizations need only make **reasonable and proportionate searches** for
access requests, and some cookie exemptions (check which). From **19 June 2026** people must
**complain to the organization first**, and organizations must have a complaints process. The
**ICO** regulates; fines up to **£17.5 million or 4%** of worldwide turnover. **PECR** governs
cookies and marketing calls, texts and emails; the 2025 Act raised PECR fines to UK GDPR levels.
The EU **renewed its adequacy decisions for the UK on 19 December 2025**, running to 27 December
2031, so EU data can still flow freely to the UK.

## European Union

**GDPR** (Regulation 2016/679) applies to organizations in the EU and to those outside that offer
goods or services to, or monitor, people in the EU.

| Topic | Rule |
|---|---|
| **Principles** | Lawfulness, fairness and transparency; purpose limitation; data minimization; accuracy; storage limitation; integrity and confidentiality; **accountability** (you must be able to show compliance) |
| **Six lawful bases** (art. 6) | Consent, contract, legal obligation, vital interests, public task, **legitimate interests** (with a balancing test). **Special categories** (health, religion, ethnicity, sexual orientation, biometrics for ID, union membership, politics) need an extra condition (art. 9) |
| **Rights** | Information, **access** (art. 15), rectification, **erasure** ("right to be forgotten", with exceptions), restriction, **portability**, **objection** (absolute for direct marketing), and protection from solely automated decisions with significant effects (art. 22) |
| **DPIA** | Required before high-risk processing (large-scale sensitive data, systematic monitoring of public areas, new technologies) |
| **DPO** | Required for public bodies and for core activities of large-scale monitoring or sensitive data |
| **Fines** | Up to **EUR 20 million or 4%** of worldwide annual turnover (whichever is higher) for the most serious breaches; EUR 10 million or 2% for others. Plus compensation claims by individuals |
| **International transfers** | Allowed to countries with an **adequacy decision** (Canada for commercial organizations under PIPEDA, the UK, and others), or with **standard contractual clauses**, binding corporate rules or derogations. **US**: the **EU-US Data Privacy Framework** (adequacy July 2023) covers certified US companies; the General Court **upheld** it on **3 September 2025** (*Latombe*, T-553/23); an **appeal** to the Court of Justice (C-703/25 P) was pending at last check |
| **Cookies** | The **ePrivacy Directive** (2002/58/EC, art. 5(3)) requires **consent** before storing or reading non-essential cookies and similar trackers; rejecting must be as easy as accepting (regulators' position) |

**EU AI Act** (Regulation 2024/1689), as amended by the **Digital Omnibus on AI** (Regulation
2026/1744, in force 27 July 2026):

| Date | What applies |
|---|---|
| **2 February 2025** | **Prohibited practices** (social scoring, manipulative AI, untargeted scraping of facial images, emotion recognition at work and school, most real-time remote biometric ID by police in public) and **AI literacy** duties |
| **2 August 2025** | Rules for **general-purpose AI models** (documentation, copyright policy, training-content summary); governance and penalties framework |
| **2 August 2026** | Most remaining provisions, including transparency duties for chatbots and deepfakes (some generative-content marking duties moved to **2 December 2026** by the Omnibus) |
| **2 December 2027** | **High-risk** systems listed in Annex III (employment, credit, education, essential services, biometrics, migration), delayed from August 2026 |
| **2 August 2028** | High-risk AI embedded in regulated products (Annex I) |

## Your rights as an individual: how to make an access request

1. **Find the right contact**: the privacy officer or "person in charge" (Quebec), data protection
   officer (EU), or the privacy contact in the privacy policy.
2. **Write** (email is fine): who you are, enough to identify you, what you want (all personal
   information about you, or specific records such as call recordings, camera footage, HR file,
   how decisions were made), and the law (for example "under section 27 of the Quebec private
   sector privacy act", "under PIPEDA", "under Article 15 GDPR", "under the CCPA").
3. **Keep proof** of the date sent; count the deadline from receipt.
4. Requests are **free** in most cases (Quebec, UK and EU, with exceptions for manifestly excessive
   ones; PIPEDA allows a minimal fee with notice). They may ask for ID; give only what's needed.
5. **No answer or a refusal**: complain to the regulator (OPC, CAI, Alberta or BC commissioner,
   state attorney general or CPPA, ICO after first complaining to the organization, the EU national
   authority).

Exceptions exist: information about other people, legal privilege, ongoing investigations, trade
secrets. Organizations must explain a refusal.

## Workplace monitoring

| Place | Rule |
|---|---|
| **Canada** | Monitoring must be for a legitimate purpose, proportionate, and disclosed (PIPEDA for federal employers; Quebec Law 25 and the Quebec Charter's right to privacy; Alberta and BC PIPA). **Ontario** requires employers with **25 or more employees** to have a **written electronic monitoring policy** (since 2022). Covert video is justified only for serious grounds with no less intrusive option |
| **US** | Employers have wide latitude on their own systems; the federal **ECPA** has business-use and consent exceptions. **New York** (since 2022), **Connecticut** and **Delaware** require notice of electronic monitoring. State all-party consent laws can apply to audio |
| **UK** | Must be lawful, necessary, proportionate and transparent; DPIA for intrusive monitoring; ICO's employment monitoring guidance (2023) |
| **EU** | GDPR plus national labour law: works councils often must agree (Germany). The European Court of Human Rights requires prior notice and proportionality (*Bărbulescu v Romania*, Grand Chamber, 2017) |

## Cameras and recordings

**Home security cameras**: allowed for your property, but point them at **your** space. Filming a
public street or a neighbour's yard can be a privacy violation and, in the EU, brings the camera
under the GDPR (*Ryneš*, C-212/13, 2014). Audio recording is more restricted than video.

**Recording a phone call or conversation you're part of:**

| Place | Rule |
|---|---|
| **Canada** | **One-party consent** for criminal law: you may record a conversation you take part in (Criminal Code s. 184(2)(a)). Recording others' private conversations you're not part of is a crime. Using or publishing a recording can still breach privacy (Quebec Civil Code arts. 35 to 37 and the Quebec Charter; provincial privacy torts and statutes). Businesses must tell callers they're recorded under privacy law |
| **US federal** | One-party consent (18 U.S.C. s. 2511(2)(d)) |
| **US states** | Most are one-party. **All-party consent** states (commonly listed): **California, Florida, Illinois, Maryland, Massachusetts, Montana, New Hampshire, Pennsylvania, Washington**; **Connecticut** (all-party for phone calls), **Nevada** (phone calls), **Oregon** (in-person conversations) and **Delaware** are partial or disputed. On an interstate call, follow the **stricter** state |
| **UK** | Individuals may generally record their own calls for personal use. Businesses may record for listed purposes under the *Investigatory Powers Act 2016* and lawful business practice regulations, with **notice** to callers and a UK GDPR basis. Sharing a recording raises data protection and confidentiality issues |
| **EU** | National law: several states make recording private conversations without consent a **crime** (Germany, StGB s. 201), others follow one-party rules. Businesses need a GDPR basis and transparency |

**Never** record to blackmail, harass or stalk; that's a crime everywhere. If you fear for your
safety, call 911/999/112; recordings of threats can go to the police.

## Data breaches: what to do

**If you're the organization:**
1. **Contain**: stop the leak, secure systems, preserve logs.
2. **Assess** what data, how many people, and the risk of harm (identity theft, fraud,
   humiliation, physical danger).
3. **Notify** the regulator and affected people within the deadlines above, with what happened, what
   data, what you're doing and what they should do.
4. **Record** it in the breach or incident register.
5. Fix the cause; review contracts with the vendor if it was their system.
Call your cyber insurer and a privacy lawyer early; insurers often require using their panel.

**If your data was exposed:**
- Change passwords (unique, with a password manager) and turn on **two-factor authentication**.
- Watch bank and card statements; consider a **credit freeze or fraud alert** (Equifax and
  TransUnion in Canada; Equifax, Experian and TransUnion in the US, where freezes are free; credit
  reference agencies in the UK).
- Be wary of **phishing** that uses the leaked data to look legitimate; the company won't ask for
  your password.
- Report identity theft to police and, in Canada, the **Canadian Anti-Fraud Centre**; in the US,
  **IdentityTheft.gov**; in the UK, **Report Fraud (which replaced Action Fraud in December 2025)** (England, Wales and Northern Ireland) or Police
  Scotland.
- You may have a claim for damages, sometimes through a **class action**; keep the notice letter.

## When to get help

For a business: a privacy lawyer before launching a product that uses sensitive data, tracking,
AI decisions or transfers abroad, and immediately after a significant breach. For individuals:
regulators handle complaints for free; legal clinics and consumer groups can help
(`finding-help.md`).
