# Mechanical Design Brief Template

- **Project / Part Name:** `<Name>` | **Rev:** `<A / 01>` | **Date:** `<YYYY-MM-DD>`
- **Target CAD Suite:** `<SolidWorks / Inventor / Fusion / Creo / NX / CATIA / Onshape / Build123d>`
- **Drawing Standard:** `<ASME Y14.5-2018 (R2024) 3rd-angle | ISO 1101:2017 / ISO 8015:2011>`

## 1. Functional Requirements & Operating Environment
- **Primary Function / Load Path:** `<Describe loads, torques, pressures, duty cycle>`
- **Operating Envelope (`L × W × H`, mm):** `<Max dimensions & keep-out zones>`
- **Environment:** `<Temp range °C, IP rating, washdown/marine/UV/chemical exposure>`
- **Target Safety Factor (`FoS`):** `<Yield / Fatigue / Proof>`

## 2. Manufacturing Process, Material & Finish
- **Process:** `<CNC | Sheet Metal | Injection Molding (ISO 20457:2026) | Casting (ISO 8062-3:2023) | Weldment | Additive>`
- **Expected Volume:** `<Proto (1–10) | Pilot (10–200) | Production (1k+)>`
- **Material & Temper:** `<e.g., Al 6061-T6, 5052-H32, 316L, PA66-GF30>`
- **Surface Finish / Coating:** `<e.g., MIL-PRF-8625 Type II/III anodize, mask threads/H7 bores>`

## 3. Datums (`3-2-1`) & COTS Interfaces
- **Primary Datum `A` (3 pts):** `<Functional seating surface>`
- **Secondary Datum `B` (2 pts):** `<Locating edge/bore>`
- **Tertiary Datum `C` (1 pt):** `<Stop/clocking feature>`
- **COTS Parts (`cots_search_and_fetch_part`):** `<Motors, bearings, fasteners, O-rings, PCBs, connectors>`

## 4. Assumptions vs Open Questions
| Item | Status (`Confirmed` / `Assumed` / `Open`) | Value / Assumption | Impact if Changed |
| :--- | :--- | :--- | :--- |
| `<e.g., Wall thickness>` | `Assumed` | `3.0 mm` | `Weight / deflection` |

## 5. Verification Plan
- [ ] `mech_calc.py` checks (`fit`, `stackup`, `fastener-pos`, `oring`, `beam`/`shaft`, `thermal`)
- [ ] `gemcad_check_step` + `VDA 4955` PDQ + baseline `action="diff"`
- [ ] 4-view + quarter cross-section renders inspected via `read_file`
- [ ] FEA/CFD (`<Native solver / CalculiX>`) if structural/thermal risk exists
