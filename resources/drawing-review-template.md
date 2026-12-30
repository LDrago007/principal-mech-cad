# 2D Engineering Drawing Redline Review Template (Lead Checker)

- **Drawing Number / Title:** `<P/N — Title>` | **Rev:** `<Rev>` | **Sheets Reviewed:** `<1..N of N>`
- **Projection & Standard Lock:** `<3rd-Angle ASME Y14.5-2018 | 1st/3rd-Angle ISO 1101:2017>`
- **Obsolete-Standard Scan:** `<List any ISO 1302 / 2768-2 / 2768-1:1989 / 128-30/-40/-50 / Y14.35-2014 hits>`

## 1. Redline Findings
| ID | Severity (`BLOCKER`/`MAJOR`/`MINOR`) | Sheet / Zone | Current Callout | Issue & Root Cause (Standard Ref) | Exact Required Fix |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `D-01` | `BLOCKER` | `S1 / C4` | `<callout>` | `<issue + std ref>` | `<replacement callout>` |

## 2. Tolerance Stackup & Fit Verification (`mech_calc.py`)
| Stack / Joint | Method (`WC`/`RSS`/`ISO 286`) | Computed Min / Max | Functional Target | Status |
| :--- | :--- | :--- | :--- | :--- |
| `<e.g., Shaft-Bore Ø20 H7/g6>` | `ISO 286-2` | `<+7 to +41 µm>` | `Sliding clearance` | `PASS` |

## 3. Complete Sheet & BOM Accounting
- Every sheet, view, layer, and BOM line reviewed (unchanged items marked *Reviewed — OK / Unchanged*).

## 4. Disposition
**`[ ] APPROVED`** | **`[ ] APPROVED WITH COMMENTS (MINOR only)`** | **`[ ] REJECT — REVISE & RESUBMIT`**
