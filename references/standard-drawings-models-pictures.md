# Standard Drawings, Reference Models & Pictorial Anchors Handbook

This handbook grounds `principal-mech-cad` in **current (2026) ISO/ASME standards**, **canonical benchmark 3D CAD/PMI models**, **standard 2D technical drawing conventions**, and **verified physical scale anchors** for reverse-engineering photos and sketches.

---

## 1. Current Standards Edition Matrix & Superseded-Standard Traps (Verified Dec 2026)

Flag legacy callouts during drawing reviews (**Mode E**) and never emit withdrawn standards on new drawings (**Mode D**).

| Domain | Legacy / Withdrawn (Flag!) | Current Active Standard | Critical Technical Change / Gotcha |
| :--- | :--- | :--- | :--- |
| **Surface texture (ISO)** | `ISO 1302:2002` / `ISO 4288` | **ISO 21920-1:2021** | Default acceptance rule switched from **16% rule** to **Max rule (`Tmax`)** — a single out-of-limit reading fails! Write `T16%` explicitly only if legacy 16% behavior is intended. |
| **General geometrical tolerances (ISO)** | `ISO 2768-2:1989` (`H`, `K`, `L`) | **ISO 22081:2021** | `-mK` / `-mH` / `-fH` geometrical classes are **obsolete**. Apply general profile/geometrical specs under ISO GPS rules. |
| **General linear/angular tolerances (ISO)** | `ISO 2768-1:1989` | **ISO 2768:2026** | Classes `f/m/c/v` and limit values stay unchanged, but scope is **narrowed strictly to sizes** (diameters, widths, angles) — **not** general distances, chamfers, or external radii. |
| **Linear sizes / envelopes (ISO)** | `ISO 14405-1:2016` | **ISO 14405-1:2025** | Defines two-point size vs envelope requirement (`E`) under ISO 8015 independence default. |
| **Views, sections, cuts & hatching (ISO)** | `ISO 128-30/-33/-34/-40/-44/-50` | **ISO 128-3:2022** | Consolidated all views, cuts, sections, and hatching rules into one part. |
| **Lines & line widths (ISO)** | Older `ISO 128-20/-24` | **ISO 128-2:2020** | Standard `1:sqrt(2)` series (`0.13 .. 2 mm`); extra-wide:wide:narrow = `4:2:1`. |
| **Dimensioning (ISO)** | `ISO 129-1:2004` | **ISO 129-1:2018 + Amd 1:2020** | Updates flag notes, indicators, and tolerance presentation rules. |
| **Geometrical tolerancing (ISO)** | Older `ISO 1101` | **ISO 1101:2017** + **ISO 8015:2011** | Independence principle by default (opposite of ASME Y14.5 Rule #1!). |
| **Undefined edges (ISO)** | `ISO 13715:2000` | **ISO 13715:2017** | Uses `+` (excess material/burr allowed) and `-` (material removal/break allowed), e.g. `+0.2` max burr, `-0.2` max edge break. |
| **Castings general tolerances (ISO)** | `ISO 8062-3:2007` | **ISO 8062-3:2023** | Casting DCTG/GCTG grades & machining allowances (`+/-` tolerances). |
| **Plastic molded tolerances (ISO)** | `ISO 20457:2018` | **ISO 20457:2026** | Updated thermoplastic/TPE/thermoset molding tolerance groups & acceptance rules. |
| **O-ring housings (ISO)** | `ISO 3601-2:2016` | **ISO 3601-2:2025** | Gland dimensions for general applications (pair with Parker ORD 5700 / manufacturer compound specs). |
| **Fits & tolerances (ISO)** | `ISO 286-1:1988` | **ISO 286-1:2010** (+ Cor 1:2013) | Fundamental deviations, IT grades, hole-basis (`H7/g6`, `H7/h6`, `H7/p6`) & shaft-basis systems. |
| **Drawing sheets / title blocks (ISO)** | — | **ISO 5457:1999 + Amd 1:2010** / **ISO 7200:2004** | Trimmed A0–A4 sizes + borders + mandatory title-block metadata fields. |
| **Projection methods (ISO)** | — | **ISO 5456-2:1996** (ortho) / **ISO 5456-3** (axonometric) | Method A (3rd-angle) vs Method E (1st-angle); isometric, dimetric, oblique projections. |
| **Screw threads / centers / springs / bearings (ISO)** | — | **ISO 6410-1:1993** / **ISO 6411** / **ISO 2162** / **ISO 8826** | Canonical simplified drawing depictions (see Section 4). |
| **GD&T (ASME)** | `ASME Y14.5-2009` / `1994` | **ASME Y14.5-2018 (R2024)** | Rule #1 envelope default; concentricity & symmetry retired (use position/profile/runout). |
| **Views & line conventions (ASME)** | — | **ASME Y14.3-2012 (R2024)** / **ASME Y14.2-2014 (R2020)** | Third-angle default, thick `0.6 mm` / thin `0.3 mm`, `3:1` arrowheads, `3 mm` min text. |
| **Sheet sizes & formats (ASME)** | Separate `Y14.1` + `Y14.1M` | **ASME Y14.1-2020** | Merged inch & metric sheet definitions into a single standard. |
| **Revision blocks (ASME)** | `ASME Y14.35-2014 (R2019)` | **ASME Y14.35-2025** | Governs revision history table, zone tracking, and change-recording rules. |
| **MBD / Digital Product Definition (ASME)** | `ASME Y14.41-2019` | **ASME Y14.41-2026** | 3D annotation planes, semantic PMI, digital dataset practices. |
| **Engineering drawing practices (ASME)** | — | **ASME Y14.100-2017** | Overall drawing governance, marking, notes, and numbering. |
| **Welding symbols** | — | **AWS A2.4:2020** (8th ed.) / **ISO 2553:2019** (5th ed.) | Never mix **ISO System A** (solid+dashed) with **System B** or **AWS A2.4** (single line). |
| **STEP exchange & PDQ** | AP203 / AP214 | **ISO 10303-242 (STEP AP242 ed. 3/4)** + **VDA 4955 / SASIG PDQ / ISO PAS 26183** | Semantic/graphic PMI + Geometric Validation Properties (GVPs: volume, area, CoG, bbox). |

---

## 2. Standard Drawing Sheet Sizes, Borders & Line-Weight Hierarchy

### 2.1 Sheet Sizes — Never Cross-Scale ISO A and ANSI 1:1

| ISO 5457 Size | Trimmed (`W x H`, mm) | Usable Space (mm)¹ | ANSI / ASME Y14.1 Size | Trimmed (`in`) | Metric (`mm`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **A0** (L) | `1189 x 841` | `1159 x 821` | **ANSI E** | `34.0 x 44.0` | `864 x 1118` |
| **A1** (L) | `841 x 594` | `811 x 574` | **ANSI D** | `22.0 x 34.0` | `559 x 864` |
| **A2** (L) | `594 x 420` | `564 x 400` | **ANSI C** | `17.0 x 22.0` | `432 x 559` |
| **A3** (L) | `420 x 297` | `390 x 277` | **ANSI B** (Ledger) | `11.0 x 17.0` | `279 x 432` |
| **A4** (P) | `210 x 297` | `180 x 277` | **ANSI A** (Letter) | `8.5 x 11.0` | `216 x 279` |

¹ ISO 5457 borders: **20 mm left filing margin**, **10 mm top/right/bottom margins**. ANSI sheets alternate aspect ratios and are **not** 1:1 interchangeable with ISO A-series sheets.

### 2.2 Line Weights & Text Proportions

| Standard | Typical Line Group | Thick / Wide (Visible, Cutting Plane) | Thin / Narrow (Dim, Ext, Hatch, Center) | Arrowhead & Text |
| :--- | :--- | :--- | :--- | :--- |
| **ISO 128-2:2020** (A4/A3) | Group 0.5 | `0.50 mm` (extra-wide `1.0 mm`) | `0.25 mm` | `4:2:1` ratio; series `0.13, 0.18, 0.25, 0.35, 0.5, 0.7, 1, 1.4, 2 mm` |
| **ISO 128-2:2020** (A1/A0) | Group 0.7 | `0.70 mm` (extra-wide `1.4 mm`) | `0.35 mm` | Maintain `>= 10 mm` spacing or readable legibility when reduced to A3 |
| **ASME Y14.2-2014 (R2020)** | Standard | `0.6 mm` min | `0.3 mm` min | `2:1` ratio; arrowheads `3:1` L:W (width >= `3x` line width); min text `h = 3 mm` (`0.12 in`); section/view letters `~2h` |

---

## 3. Orthographic Projection & Section-Cut Visual Rules

See [ref-projection-symbols.svg](../resources/ref-projection-symbols.svg) for the exact `ISO 5456-2` truncated-cone graphics (`d = h`, `D = 2h`, standard `h` steps `3.5, 5, 7, 10, 14, 20 mm`).

- **Third-Angle (ASME Y14.3 / ISO Method A):**
  - Glass-box rule: right-side view sits on the **right** of the front view; top view sits **above**.
  - **Symbol invariant:** Concentric circles on left, trapezoid on right -> **small end faces the concentric circles**.
- **First-Angle (ISO Method E):**
  - Object-between-viewer-and-plane rule: left-side view sits on the **right** of the front view; top view sits **below**.
  - **Symbol invariant:** Trapezoid on left, concentric circles on right -> **large end faces the concentric circles**.
- **Section Hatching Rules (`ISO 128-3:2022` / `ASME Y14.3`):**
  - Continuous narrow lines at **45 deg** to primary outline/axis (change direction or spacing for adjacent mating parts; black-fill ultra-thin gasket/sheet sections when hatching is unreadable).
  - **Do NOT hatch longitudinal cuts** through **ribs, webs, spokes, gussets, shafts, bolts, screws, nuts, rivets, pins, keys, or rolling bearing balls/rollers** (cross-sections perpendicular to their axis *are* hatched). Never confuse an unhatched rib with a cutout/air gap!

---

## 4. Canonical Symbol Decoder (Prevent Misreads & Misdrafting)

See [ref-weld-and-thread-symbols.svg](../resources/ref-weld-and-thread-symbols.svg) for visual schematics.

| Symbol / Feature | Standard | How It Looks / Critical Rule | Common Mistake to Catch |
| :--- | :--- | :--- | :--- |
| **External Thread (end view)** | `ISO 6410-1:1993` | Full thick circle (crest/major OD) + **~3/4 thin arc** (root/minor ID) | Modeling an arc slot or interrupted lip! |
| **Internal Tapped Hole (end view)** | `ISO 6410-1:1993` | Full thick inner circle (tap drill/minor) + **~3/4 thin outer arc** (nominal OD) | Reading the outer thin circle as the drilled bore! |
| **Center Hole** | `ISO 6411` | Simplified angled tick + designation (e.g. `ISO 6411-A 2.5/6.3`, Types A/B/R) | Omitting center holes on ground/turned shafts or drafting full profile unnecessarily |
| **Springs** | `ISO 2162-1/-2` | Simplified straight wire centerline / zig-zag + spring rate/load table | Expecting literal helical coils in 2D ortho views |
| **Rolling Bearings** | `ISO 8826-1/-2` | Boxed X / simplified raceway+ball icon in assemblies | Drawing full ball-cage geometry or misreading bearing seat shoulders |
| **Surface Texture** | `ISO 21920-1:2021` | Checkmark + bar (`Ra`, `Rz`, process, lay); **default is `Tmax`** | Assuming legacy `ISO 1302` **16% rule** without explicit `T16%` |
| **Undefined Edges** | `ISO 13715:2017` | Corner symbol with `+value` (max burr/excess) or `-value` (max removal/break) | Reversing sign (`+0.2` permits a 0.2 mm burr; `-0.2` calls for an edge break/recession!) |
| **Weld Symbol — ISO System A** | `ISO 2553:2019` | **Dual line** (solid + dashed): symbol on **solid** = arrow side, **dashed** = other side | Reading above/below instead of solid vs dashed! |
| **Weld Symbol — ISO System B** | `ISO 2553:2019` | **Single line**: **below** = arrow side, **above** = other side | Mixing System A and System B on the same drawing |
| **Weld Symbol — AWS** | `AWS A2.4:2020` | **Single line**: **below** = arrow side, **above** = other side (vertical leg of fillet triangle on **left**) | Putting fillet vertical leg on right or using ISO dashed line |

---

## 5. Canonical Standard 3D Reference Models & Public Drawing Benchmarks

Use these authoritative sources to benchmark PMI layout, STEP AP242 fidelity, feature recognition, and real-world COTS assemblies — never rely on ad-hoc toy cylinders.

| Source / Dataset | What It Contains | How `principal-mech-cad` Uses It | URL |
| :--- | :--- | :--- | :--- |
| **NIST MBE PMI Validation & Conformance Test Cases** | `CTC-01..05` (Combined Test Cases: complex partial GD&T), `FTC-06..11` (Fully-Toleranced Parts per ASME Y14.5 / Y14.41), native CAD (SolidWorks, NX, Creo, CATIA) + **STEP AP242** + **2D drawings** | Gold-standard reference for GD&T datum hierarchies, composite FCFs, semantic/graphic PMI, and manufacturing drawing completeness | https://www.nist.gov/el/systems-integration-division-73400/mbe-pmi-validation-and-conformance-testing |
| **NIST Interactive PMI Browser & GitHub** | Visual browser of annotations & 2D drawings; **STEP File Analyzer and Viewer (SFA)** | Verify AP242 semantic PMI formatting and inspect benchmark annotations | https://pages.nist.gov/CAD-PMI-Testing/ and https://github.com/usnistgov/CAD-PMI-Testing |
| **MBx-IF / CAx-IF** | Interoperability guidelines, `CTC`/`FTC`/`STC` test suites, validation-property rules | Check STEP AP242 assembly, kinematics, PMI, and GVP conformance | https://www.mbx-if.org |
| **ABC Dataset** | ~1M parameterized B-Rep CAD models (STEP, Parasolid, STL) | Feature/surface continuity & B-Rep topology reference benchmark | https://deep-geometry.github.io/abc-dataset/ |
| **McMaster-Carr / TraceParts / 3DContentCentral** | Vendor-certified COTS STEP/native CAD + dimensioned 2D catalog drawings | Ground real fasteners, bearings, linear rails, couplings, seals, valves | https://www.traceparts.com (plus `cots_search_and_fetch_part`) |
| **GrabCAD Community Library** | Real-world multi-part mechanical assemblies & community drawings | Reference industrial layouts only — **always audit geometry/tolerances** before reusing | https://grabcad.com |

### STEP AP242 / VDA 4955 / SASIG PDQ Model Quality Gates
Check exported `.step` files (`gemcad_check_step` + native kernel audits) against these industrial criteria:
- **Topology:** Zero open/free edges (for solids), zero non-manifold edges, zero self-intersecting faces, zero duplicate/zero-area sliver faces.
- **Geometry:** Adjacent face gaps within kernel stitching tolerance (`G0`), smooth tangency (`G1`) / curvature (`G2`) across fillets/Class-A blends, no twisted/degenerate NURBS patches.
- **Geometric Validation Properties (GVPs):** Record volume (`mm^3`), surface area (`mm^2`), center of gravity (`x, y, z`), and axis-aligned bounding box alongside every released STEP AP242 so downstream CAM/CAE/CMM verifies zero translation loss.

---

## 6. Photo / Sketch / Picture Reverse-Engineering Scale Anchors

### 6.1 Camera Geometry & Ellipse Foreshortening
- **Orthographic / tele-photo vs perspective:** Check parallel edges — if they converge, identify vanishing points (1-, 2-, or 3-point perspective) before trusting apparent length ratios.
- **True circle tilt recovery:** A circular hole/flange viewed at angle $\theta$ from its plane appears as an ellipse with major axis $a$ and minor axis $b$: $\sin\theta = b/a$ (where $\theta = 90^\circ$ is face-on, circle). Always anchor dimensions along lines **parallel to the calibrated plane**.
- **Axonometric drawings (`ISO 5456-3`):** In standard isometric projection, axes sit $120^\circ$ apart ($30^\circ$ from horizontal); apparent edge ratios along X/Y/Z remain equal (`1:1:1` in CAD isometric views; theoretical scale factor `0.816` per axis).

### 6.2 Verified Hardware Scale Anchors (Commonly Visible in Photos)

**`ISO 4762` Metric Socket Head Cap Screws (mm):**

| Thread (`d`) | Pitch (`P`) | Max Head OD (`dk`) | Max Head Height (`k`) | Hex Key (`s`) |
| :--- | :--- | :--- | :--- | :--- |
| **M3** | `0.50` | `5.50` | `3.00` | `2.5` |
| **M4** | `0.70` | `7.00` | `4.00` | `3.0` |
| **M5** | `0.80` | `8.50` | `5.00` | `4.0` |
| **M6** | `1.00` | `10.00` | `6.00` | `5.0` |
| **M8** | `1.25` | `13.00` | `8.00` | `6.0` |
| **M10** | `1.50` | `16.00` | `10.00` | `8.0` |

**`NEMA` Stepper Motor Mounting Flanges (mm):**

| Frame | Faceplate Square | Pilot Boss (`dia.`) | Adjacent Hole Spacing | Bolt Circle (`BCD`) | Typical Fastener |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **NEMA 17** | `~42.3 x 42.3` | `Ø22.0` | `31.0 x 31.0` | `43.8` | `4 x M3` |
| **NEMA 23** | `~56.4–57.0` | `Ø38.1` (`1.500 in`) | `47.14 x 47.14` (`1.856 in`) | `66.67` (`2.625 in`) | `4 x M5` (or `#10`) |
| **NEMA 34** | `~85.0–86.0` | `Ø73.0` (`2.875 in`) | `69.6 x 69.6` (`2.74 in`) | `98.4` (`3.875 in`) | `4 x M6` / `1/4 in` |

**`ISO 15` Deep Groove Ball Bearings (`bore x OD x width`, mm):**

| Designation | Bore (`d`) | Outer Dia. (`D`) | Width (`B`) |
| :--- | :--- | :--- | :--- |
| **608** | `8` | `22` | `7` |
| **6201** | `12` | `32` | `10` |
| **6204** | `20` | `47` | `14` |
| **6205** | `25` | `52` | `15` |

---

## 7. Visual & Drawing Sign-Off Acceptance Matrix

Before declaring any Mode B, C, D, or E task complete, verify every applicable row against fresh `read_file` renders or `gemcad_viewer_open`:

| Check | Pass Criteria | Fail = Action |
| :--- | :--- | :--- |
| **Photo -> 3D (Mode B)** | Matching-camera silhouette matches photo proportions; calibrated hole ratios & fastener sizes agree; unobserved walls/bosses explicitly labeled *Inferred* | Adjust parametric ratios & re-render |
| **2D Drawing -> 3D (Mode C)** | Projection symbol matches view placement; no mirrored features; bounding box & mass match title block; canonical shorthand symbols decoded cleanly (zero fake cut-slots for threads/ribs) | Re-verify Section 3 & 4 before rebuilding |
| **3D -> 2D Drawing (Mode D)** | Single locked standard system (no ISO/ASME mixing); current 2026 edition callouts; zero overlapping text/leaders; 3-2-1 DRF functional; unhatched ribs/shafts/fasteners; line-weight contrast (`>= 2:1`) legible; revision/BOM/title block complete | Fix clutter, datum scheme, or note conflicts & re-export |
| **STEP / Model PDQ** | Watertight B-Rep solid, zero non-manifold/open/sliver edges, `gemcad_check_step` reviewed with correct `process` (or `'general'`), baseline diff (`declared_scope`) free of collateral shifts, GVPs logged | Heal/remodel `blatant_defect` items; visually inspect `borderline_nuanced` warnings |
