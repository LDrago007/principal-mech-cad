# Worked Golden Benchmark Examples (`Mode A`, `B`, `C`, `E`)

Use these worked examples as calibration references whenever executing workflows across real parts, photos, blueprints, and lead-checker audits. Visual companions:
- [ref-worked-nema23-bracket.svg](./ref-worked-nema23-bracket.svg) — `ASME Y14.5-2018` Third-Angle sample part drawing (`NEMA 23` motor mount)
- [ref-worked-flange-drawing.svg](./ref-worked-flange-drawing.svg) — `ISO 1101:2017 / ISO 128-3:2022` First-Angle sample flanged housing drawing

---

## Example 1 — Mode A (Concept -> 3D + Calcs): `NEMA 23` CNC Motor Bracket

**Prompt:** *"Design a rigid CNC aluminum bracket to mount a 1.2 kg NEMA 23 stepper motor on a flat steel frame."*

1. **Design Brief & Standards Lock:**
   - Process: 3-axis CNC milled from `Al 6061-T6` plate/block; finish: `MIL-PRF-8625 Type II` clear anodize (mask Datum `A` grounding pad if EMC required).
   - Standard: `ASME Y14.5-2018 (R2024)`, Third-Angle (`ASME Y14.3-2012 (R2024)`), inches or metric (`mm` chosen here).
   - `3-2-1` Datums: `A` = frame mounting face (3 pts), `B` = lower locating edge (2 pts), `C` = side stop edge (1 pt).
2. **COTS Interface & RMS Parameter Tree:**
   - Motor faceplate: `~56.4 × 56.4 mm` → bracket face width `W = 65.0 mm`, thickness `T = 8.0 mm`.
   - Pilot bore: `Ø38.2 mm` (`+0.1 / 0`) clearing `Ø38.1 mm` boss.
   - Bolt pattern: `4× M5` fixed tapped holes in motor → `47.14 × 47.14 mm` square (`BCD = 66.67 mm`).
   - Clearance holes (`ISO 273` medium): `Ø5.5 mm` (`H_mmc = 5.50`, `F_mmc = 5.00`). Fixed fastener formula:
     `T_pos = (5.50 - 5.00) / 2 = 0.25 mm` → **`⌖ | ⌀0.25 Ⓜ | A | B | C`**.
   - Edge distance check: `(65.0 - 47.14) / 2 = 8.93 mm` = `1.79d ≥ 1.5d` (**PASS**).
   - Corner fillets: `R3.0 mm` internal gusset/pocket roots (standard `Ø6 mm` endmill).
3. **First-Principles Sanity Math (5g shock = `60 N` at `L = 65 mm` overhang, `b = 65 mm`, `h = 8 mm`, `E = 69 GPa`):**
   - `I = 65 × 8³ / 12 = 2773.3 mm⁴`, `M = 60 × 65 = 3900 N·mm`
   - Bending stress `σ = M·c / I = 3900 × 4 / 2773.3 = 5.62 MPa` (`<< Sy = 276 MPa`).
   - Tip deflection `δ = F·L³ / (3·E·I) = 0.0287 mm` (gusset ribs added to boost natural frequency against stepper resonance!).
4. **Sign-Off:** Render 4-view + quarter section, pin baseline, run `gemcad_check_step(process='cnc')`, export `STEP AP242` + `.SLDDRW`/`.DXF` matching [ref-worked-nema23-bracket.svg](./ref-worked-nema23-bracket.svg).

---

## Example 2 — Mode B (Photo -> 3D): Tilted Pillow-Block Bearing Housing

**Input:** Perspective smartphone photo showing a machined aluminum bearing housing with visible socket-head bolts and a circular bearing bore.

1. **Camera Classification:** Converging base edges → 2-point perspective. Measure near image center to minimize wide-angle barrel distortion.
2. **Scale Anchor (`ISO 4762`):** Visible `M6` SHCS head spans `32.0 px` along the plane-parallel major axis. Verified `dk = 10.0 mm` → local scale **`3.20 px/mm`**.
3. **Ellipse Foreshortening Recovery:** Outer bearing pocket ellipse measures major `a = 150.4 px`, minor `b = 75.2 px`.
   - Tilt angle relative to bore plane: `θ = arcsin(75.2 / 150.4) = 30.0°`.
   - True outer bore diameter: `150.4 / 3.20 = 47.0 mm` → matches **`ISO 15` `6204`** deep-groove ball bearing (`20 × 47 × 14 mm`)!
4. **Observed vs Inferred Decomposition:**
   - *Directly observed:* Central `Ø47` bearing bore, 2 flange ears, 2× `M6` SHCS slots, external chamfers, milled toolmarks.
   - *Inferred (ask user if critical):* Internal snap-ring groove (`DIN 472`), backside shaft clearance diameter, exact bearing fit (`H7` vs `K7`), base flatness/mounting bolt spacing, alloy (`6061-T6` vs cast `A356`).
5. **Visual Loop:** Build parametric model keyed to `bearing_od = 47.0`, render at matching `30°` elevation, overlay side-by-side against photo via `read_file`.

---

## Example 3 — Mode C (2D Drawing -> 3D): Flanged Housing (`ISO First-Angle`)

Reference visual: [ref-worked-flange-drawing.svg](./ref-worked-flange-drawing.svg).

1. **Title Block Lock:**
   - Projection symbol: trapezoid on LEFT, large end facing concentric circles on RIGHT → **`ISO 5456-2` Method E (First-Angle)**! Right-side section `A-A` therefore shows cut looking from the **left**.
   - Standards: `ISO 8015:2011` / `ISO 1101:2017`, `ISO 2768:2026` Class `m` (sizes only), `ISO 22081:2021`, `ISO 21920-1:2021` (`Tmax` default!), `ISO 13715:2017`.
2. **Symbol Pre-Pass (Zero False Geometry!):**
   - `4×` bolt circle holes with **full thick inner circle + 3/4 thin outer arc** → `ISO 6410-1` **`M8 × 1.25 - 6H`** tapped holes (NOT counterbores or key slots!).
   - Longitudinal gusset rib inside Section `A-A` is **white (unhatched)** per `ISO 128-3:2022` — model as a solid `6 mm` triangular rib, NOT a pocket cutout!
   - Bore callout **`Ø20 H7 Ⓔ`** (`ISO 286-2` `20.000..20.021 mm`) + envelope modifier `Ⓔ` (`ISO 14405-1:2025`). Mating `g6` shaft (`19.980..19.993 mm`) gives **`+7 to +41 µm` sliding clearance**.
   - Edge callout **`-0.2`** (`ISO 13715:2017`) → external deburr/edge break max `0.2 mm` (NOT `+0.2` burr allowance!).
   - General surface note **`Ra 0.8`** on bore (`Tmax` — zero profile readings may exceed `0.8 µm`).
3. **Target Geometry:** Model nominal `Ø20.000` (or mean-of-tolerance `Ø20.0105` if flagged for CAM/CMM). Verify bounding box & mass match title block `< 2%`.

---

## Example 4 — Mode E (Lead Checker Redline): Deliberately Flawed Shop Drawing

Audit of a submitted vendor sheet `BRK-402 Rev A` (`Al 6061-T6`, `Type III Hard Anodize`, `ISO`):

| ID | Severity | Zone | Current Callout | Issue & Root Cause (Standard Ref) | Required Fix |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `D-01` | **`BLOCKER`** | Title / Views | 3rd-angle symbol with left view on RIGHT | Projection mismatch mirrors part (`ISO 5456-2`) | Match symbol to actual view layout (`Method E` or re-project views to `Method A`) |
| `D-02` | **`BLOCKER`** | `S1 / C3` | `Ø20 H7` + `MIL-PRF-8625 Type III (50 µm)` (no mask note) | Hard anodize builds `~25 µm/side` (`50 µm` dia. shrink!) — wipes out `21 µm` `H7` band | Add `MASK Ø20 H7 BORE & DATUM A PRIOR TO ANODIZE` or specify dimensions `AFTER FINISH` |
| `D-03` | **`MAJOR`** | Title Block | `ISO 2768-mK` & `ISO 1302 Ra 1.6` | Both **withdrawn** (`ISO 2768-2` → `ISO 22081:2021`; `ISO 1302` `16%` → `ISO 21920-1:2021` `Tmax`!) | Update to `ISO 2768:2026 Class m (sizes only)` + `ISO 22081:2021` + `ISO 21920-1:2021` (`Tmax` or `T16%`) |
| `D-04` | **`MAJOR`** | `S1 / B2` | `6061-T6`, bend `R = 2.0 mm` (`T = 2.0 mm`) | `1×T` air bend cracks `6061-T6` along grain | Change alloy to **`Al 5052-H32`** or increase inside radius to `≥ 4–6 mm` (`2–3×T`) |
| `D-05` | **`MAJOR`** | `S1 / D4` | Fillet weld `a 5` on `ISO` dashed line + `AWS` tail note | Mixing `ISO 2553 System A` & `AWS A2.4`; confirm throat `a=5` (`z≈7`) vs leg `z=5` | Lock one weld standard (`ISO 2553:2019 Sys A/B` or `AWS A2.4:2020`) and clarify `a` vs `z` |
| `D-06` | **`MINOR`** | `S1 / B5` | `Ø20 H7` without `Ⓔ` | Under `ISO 8015:2011` independence, bore form isn't envelope-coupled to `H7` size | Add `Ⓔ` per `ISO 14405-1:2025` for guaranteed pin/shaft assembly |

**Disposition:** **`REJECT — REVISE & RESUBMIT`** (`2 BLOCKER`, `3 MAJOR`, `1 MINOR`).
