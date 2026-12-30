# Production Manufacturing Drawings Guide (3D -> Shop-Ready 2D)

Use this guide for **Mode D** across SolidWorks (`.SLDDRW`), AutoCAD (`.DWG`/`.DXF`), Inventor, Fusion, Creo, NX, CATIA, Onshape, and Build123d/`ezdxf`. Follow one locked standard system (**ASME** or **ISO**) per drawing package.

---

## 1. Pre-Drafting Engineering Lock (Do Before Placing a Single View!)

1. **Choose One Standard System & Sheet Family:**
   - **ASME Package:** `ASME Y14.5-2018 (R2024)` + `Y14.1-2020` (ANSI A–E) + `Y14.2-2014 (R2020)` (`0.6/0.3 mm`, `3:1` arrows, `3 mm` min text) + `Y14.3-2012 (R2024)` (3rd-angle) + `Y14.35-2025` (rev block) + `AWS A2.4:2020` (welds).
   - **ISO Package:** `ISO 1101:2017` + `ISO 8015:2011` + `ISO 14405-1:2025` + `ISO 5457` (A0–A4, `20 mm` left filing margin / `10 mm` borders) + `ISO 7200:2004` + `ISO 128-2:2020` (`0.50/0.25` A4–A3, `0.70/0.35` A1–A0) + `ISO 128-3:2022` + `ISO 129-1:2018+A1:2020` + `ISO 2768:2026` (sizes only) + `ISO 22081:2021` + `ISO 21920-1:2021` (`Tmax` default) + `ISO 13715:2017` + `ISO 2553:2019` (System A or B).
   - Reference NIST MBE PMI test cases (`CTC-01..05`, `FTC-06..11`) as benchmarks for complete datum hierarchies and GD&T completeness.
2. **Establish Functional 3-2-1 Datum Reference Frame (`A-B-C`):** Assign datums to actual mating/locating surfaces, **never** arbitrary construction planes or unmachined parting faces (unless intentional casting datum targets `A1/A2/A3`!).
3. **Convert Tolerance Stackups Into GD&T:**
   - Replace `±X/±Y` coordinate box tolerancing on mating clearance holes with **diametral Position at MMC** (`⌖ | ⌀T Ⓜ | A | B | C`) using fixed/floating fastener formulas (`mech_calc.py`).
   - Add **Envelope `(E)`** on ISO drawings wherever cylindrical shaft-in-bore fits (`ISO 286` `H7/g6`, `H7/h6`, `H7/p6`) require guaranteed assembly clearance.

---

## 2. View Selection & Sheet Layout Discipline

- **Minimum complete views:** Choose the Front view showing the most informative contour & longest horizontal dimension. Add only views that communicate unique geometry (often Front + Top + 1 Section + Isometric shaded reference; sheet metal adds a `FLAT PATTERN` view with bend table!).
- **Section Cuts (`ISO 128-3:2022` / `ASME Y14.3`):** See [ref-section-and-line-weights.svg](../resources/ref-section-and-line-weights.svg).
  - Hatch solid cut metal at `45°`; alternate angle/spacing on adjacent parts.
  - **Leave unhatched when cut longitudinally:** ribs, webs, gussets, spokes, shafts, bolts, screws, nuts, pins, keys.
  - Solid-fill ultra-thin gaskets/shims/sheet sections where hatching disappears.
- **Detail Views:** Circle tight radii, O-ring glands (`ISO 3601-2:2025`), undercuts (`DIN 509`), snap-ring grooves (`DIN 471/472`), and thread runouts at `2:1`–`5:1` scale.
- **Isometric View:** Label `ISOMETRIC — REFERENCE ONLY (NTS)`; suppress cluttering hidden lines and dimensions.
- **Spacing & Hygiene:** Leave generous margins for dimension chains (minimum `10–12 mm` first line offset from outline, `7–10 mm` between stacked lines). **Zero crossing dimension lines over text, zero leaders crossing FCFs.**

---

## 3. Dimensioning, Callouts & Notes Checklist

1. **Function-Driven Dimensioning:** Dimension from functional datums (Datum Baseline / Ordinate), **not** chain-stacking across non-critical walls. Avoid duplicate/over-constrained dimensions (put informative totals in parentheses `(120.0)` / `REF`).
2. **Hole & Thread Callouts:** Combined callout (`4× ⌀6.6 THRU / ⌴ ⌀11.0 ↧ 6.5` or `4× M6×1.0 - 6H ↧ 12.0 / ⌀5.0 ↧ 15.0`) — include pilot drill depth + full thread depth (account for tap lead-in!), countersink angle (`90°` metric, `82°` imperial UTS), and pitch.
3. **Coating / Plating Build-Up Notes:** Explicitly state **`DIMENSIONS APPLY BEFORE / AFTER [ANODIZE / ZINC / HARD CHROME / POWDER COAT]`**! Remember Type III hard anodize grows `~50%` outward / `~50%` inward (`25–50 µm` total → `25–50 µm` diameter change per side!).
4. **Surface Texture & Edge Notes:** Apply `ISO 21920-1:2021` general roughness in upper-right / title area + local overrides on O-ring glands (`Ra 0.4–0.8`), bearing seats (`Ra 0.4–0.8`), datum faces (`Ra 1.6`). Remember `Tmax` default! Add `ISO 13715:2017` edge break (e.g., `-0.2` / `0.2–0.5` deburr) or explicit `BREAK ALL SHARP EDGES 0.2 MAX`.
5. **Title Block, Revision Block & BOM:**
   - **Title block:** Part number, title, rev, material + standard/temper, finish spec, units, projection symbol, scale, mass, general tolerance block, Drawn/Checked/Approved + date, sheet `1 OF N`.
   - **Revision block (`ASME Y14.35-2025` / ISO):** Rev letter/number, zone, description of change, ECO/date, approver.
   - **Assembly BOM & Balloons:** Item #, Qty, Part Number, Description (include exact COTS spec: e.g., `SHCS M6×20, ISO 4762, Class 12.9`), Material/Make-Buy, Reference Note. Balloons aligned horizontally/vertically, zero crossing leaders, every BOM row ballooned once!

---

## 4. Platform Export & Verification

- **SolidWorks / Inventor / Creo / NX / CATIA:** Drive views from native parametric models; bind title-block/BOM fields to native custom properties (`Material`, `Mass`, `PartNo`, `Revision`) — never hardcode editable text!
- **Open-Source (`Build123d` / `FreeCAD TechDraw` / `ezdxf`):** Separate DXF layers cleanly (`0_BORDER`, `VISIBLE` thick, `HIDDEN` dashed thin, `CENTER` dash-dot thin, `DIMS`, `HATCH`, `TEXT`, `TITLE`), set true lineweights in `DXF`/`PDF` plot table, and export both vector PDF + `DXF` (`R2018`).
- **Mandatory Visual Sign-Off:** Open every exported sheet via `read_file` (rasterized high-res PNG/PDF) and inspect against Section 7 of [standard-drawings-models-pictures.md](./standard-drawings-models-pictures.md) — **never** release a sheet without visually inspecting every zone!
