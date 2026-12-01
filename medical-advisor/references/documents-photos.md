# Reading health documents and photos, and the lab tool

Last checked: December 2026. People share prescriptions, medicine labels, lab printouts, imaging
reports, discharge summaries and photos of rashes, wounds or swelling. What each can and can't
tell you, and how to use the lab tool.

**Privacy first.** Ask people to cover their name, date of birth, health card number (RAMQ,
OHIP, NHS number), medical record number and address before sharing. You never need them.

## Prescriptions and medicine labels

Read:
- **The medicine**: brand and generic name, strength (for example 500 mg), form (tablet,
  extended-release, liquid with concentration per mL).
- **Directions**: how much, how often, how long, with or without food. Latin abbreviations still
  appear: OD or QD once daily, BID twice, TID three times, QID four times, PRN as needed, HS at
  bedtime, PO by mouth. Spell them out for the person.
- **Quantity and refills**, prescriber, pharmacy and dispensing date.
- **Auxiliary labels**: "may cause drowsiness", "avoid alcohol", "take with food", "avoid sun".

Check against what they told you: a different strength than expected, two products with the same
ingredient (very common with acetaminophen/paracetamol), or a medicine that interacts with another
on their list (`medicines-basics.md`, `dosing-safety.md`). Any doubt goes to the pharmacist, who
can check the full profile.

**Liquid medicines**: the concentration (mg per mL) differs between infant and children's
products. Read the label strength every time and use the device that comes with the product.

## Lab reports

1. Find **each test's result, unit, and the lab's reference range** (printed next to it).
2. Note flags (H, L, critical) and whether this is a repeat with earlier values.
3. Explain with `lab-results.md`, using **the lab's range**, not a generic one.
4. Several mildly abnormal results often have one explanation (dehydration, a recent illness,
   fasting or not, a medicine). One slightly out-of-range value in a healthy person is often
   repeated before anything is done.
5. A result the lab called **critical** (very high potassium, very low sodium or haemoglobin,
   very high glucose with symptoms) usually means the clinic will call: if they haven't and the
   person feels unwell, same-day care.

### The lab tool

`scripts/lab_convert.py`, standard library only:

```
python scripts/lab_convert.py convert glucose 6.1 mmol/L     # to mg/dL
python scripts/lab_convert.py convert ldl 100 mg/dL           # to mmol/L
python scripts/lab_convert.py convert a1c 6.5 %               # to mmol/mol
python scripts/lab_convert.py egfr 88 umol/L 50 F             # CKD-EPI 2021, adults
python scripts/lab_convert.py bmi 80 175                      # kg, cm (or --imperial lb, in)
python scripts/lab_convert.py list
```

It changes units and runs the formulas; it doesn't interpret against a person's own range. Show
the input next to the result.

## Imaging and other reports

Read the **impression or conclusion first**: it's the radiologist's summary and what the referring
doctor acts on. Then explain the findings' terms (`imaging-reports.md`): common incidental and
age-related findings, what follow-up a category usually means (BI-RADS, Lung-RADS, TI-RADS and
others), and questions for the doctor. ECG printouts, pathology reports and discharge summaries:
explain the terms and the plan, flag anything that sounds urgent, and send diagnostic questions to
the treating team.

**Images themselves** (a photo of an X-ray, a CT or MRI screen, a DICOM file): describe only what
is clearly visible and say plainly that reading scans needs a radiologist with the full images and
history. Never diagnose a fracture, tumour, stroke or anything else from an image.

## Photos of the body (rashes, moles, wounds, swelling, eyes)

A photo helps but misses texture, warmth, depth, smell, how fast it's changing and the rest of the
body. Lighting changes colour, especially on darker skin, where redness can look purple, brown or
grey.

1. **Red flags first**: spreading redness with fever or a red streak, a wound with pus or a
   smell, a rash that doesn't fade when pressed with a glass (non-blanching, especially with fever
   or in a child: emergency), blistering or peeling skin over large areas, a swollen painful calf,
   facial or lip swelling with breathing trouble, a mole with features from the ABCDE list
   (`skin.md`), a red painful eye with vision change, a bite with a target-shaped rash (Lyme
   areas).
2. **What it could be**, common first, with what would tell them apart.
3. **What to do now and how soon to be seen**.
4. **Ask for**: a photo in daylight with a coin or ruler for scale, a second photo in a day or two
   to see change, and the symptoms that go with it (itch, pain, fever, new medicines).

**Children and intimate areas**: don't ask for photos of a child's or anyone's intimate areas.
Describe what to look for in words, and send them to a clinician, who can examine in person or
through a secure telehealth service.

## Wearables and home devices

Smartwatch ECG and heart-rate alerts, pulse oximeters and home blood pressure cuffs give useful
trends but can be wrong (movement, cold fingers, wrong cuff size, nail polish and darker skin
with some oximeters). Teach proper technique (`cardiovascular.md` for blood pressure), and treat a
worrying reading with symptoms as real until checked.
