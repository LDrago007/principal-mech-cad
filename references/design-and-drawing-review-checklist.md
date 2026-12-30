# 3D CAD & Engineering Drawing Lead Checker Audit Checklist

Use this checklist for **Mode E** reviews. Classify every finding strictly by severity:
- **`BLOCKER`:** Cannot be manufactured, cannot assemble, structurally unsafe (`SF < 1.0`), corrupt B-Rep/STEP, mirrored projection flip, missing critical dimension/fit, withdrawn standard creating acceptance dispute (`ISO 1302` `16%` vs `Tmax`), or safety/regulatory failure.
- **`MAJOR`:** High risk of scrap, rework, field failure, galling, corrosion, binding under worst-case tolerance, high machining cost (deep pockets, sharp internal corners, missing draft), ambiguous GD&T, or wrong weld size (`a` vs `z`).
- **`MINOR`:** Drafting clutter, non-standard note wording, cosmetic inconsistency, suboptimal balloon layout, minor over-dimensioning, or cleanup recommendation.

Account for **every part, sheet, and layer** — mark clean items explicitly as *Reviewed — OK / Unchanged*.

---

## A. 3D CAD Model & Assembly Audit

1. **Geometric / STEP PDQ Integrity (`VDA 4955` / `SASIG PDQ` / `gemcad_check_step`)**
   - [ ] Watertight manifold solid (zero open/free/non-manifold edges, zero self-intersections, zero sliver/zero-area faces)
   - [ ] `G0` stitching clean; `G1`/`G2` tangency smooth on structural fillets and Class-A blends
   - [ ] Feature tree / RMS healthy (zero rebuild warnings, zero dangling references, named native parameters, no magic literals)
   - [ ] `gemcad_query_model_db` baseline diff clean (`declared_scope=[...]`) — zero collateral part shifts or volume changes
2. **Interference, Clearance & Kinematics**
   - [ ] Static interference check = `0.00 mm³` (except deliberate press fits / modeled threads / gasket compression)
   - [ ] Full-stroke swept-volume check on moving linkages, cables, fasteners, and latches
   - [ ] Tool access envelope verified (hex key, socket wrench, driver shaft clearance, torque wrench swing!)
3. **Structural, Fastener & Seal Sanity (`mech_calc.py` + FEA)**
   - [ ] Load path continuous; no sharp stress risers at load-bearing corners (`Kt` checked)
   - [ ] Thread engagement adequate: Steel-in-steel `≥ 1.0d`, Steel-in-Al `≥ 1.5–2.0d`, Steel-in-cast-iron `≥ 1.5d` (or Helicoil/insert!)
   - [ ] Bolt edge distance `≥ 1.5d`–`2.0d` from sheared/machined edge; spacing `≥ 3d`
   - [ ] O-ring gland (`ISO 3601-2:2025`): squeeze `15–30%` static (or manufacturer spec), groove fill `≤ 85%` (thermal swell room!), lead-in chamfer `15–20°`
   - [ ] Thermal expansion mismatch ($\Delta L = \alpha L \Delta T$) checked across Al-steel / metal-polymer assemblies
   - [ ] FEA sanity: check `fea_trust`, mesh convergence, boundary-condition realism (no rigid singularity cheating!), FoS vs domain target
4. **DFM / DFA Process Readiness**
   - [ ] **CNC:** Internal corner radii `≥ 1/3` pocket depth (prefer standard endmill `R`), pocket depth `≤ 4×` tool dia, avoid 5-axis undercuts unless justified, clamp/datum accessibility
   - [ ] **Sheet Metal:** Inside bend radius `≥ 1×T` (alloy-dependent), hole-to-bend distance `≥ 2.5×T + R`, flange length `≥ 4×T`, bend reliefs present, K-factor stated
   - [ ] **Injection Molding / Casting:** Uniform nominal wall thickness, ribs `≤ 0.5–0.6×` wall (avoid sink marks!), draft `≥ 1–2°` per side (`+1°` per `0.025 mm` texture depth), gussets/coring, parting line & ejector pin surfaces clear, `ISO 8062-3:2023` / `ISO 20457:2026` tolerances realistic
   - [ ] **Weldments:** Weld torch access, weld distortion allowances, avoid stacked parallel fillet welds causing brittle HAZ, stress-relief heat treat noted before finish machining
   - [ ] **Materials & Corrosion:** Galvanic compatibility (e.g., bare 6061 Al + 316 SS / CF in salt fog → isolate/anodize/passivate!), temper matches forming/machining need

---

## B. 2D Manufacturing Drawing Lead Checker Audit

1. **Title Block, Standards & Obsolete-Edition Traps**
   - [ ] Projection symbol matches actual views ([ref-projection-symbols.svg](../resources/ref-projection-symbols.svg)) — **BLOCKER if flipped!**
   - [ ] Single standard system (never mixed ASME/ISO rules, units, or decimal markers)
   - [ ] Flag withdrawn standards: `ISO 1302` (`→ ISO 21920-1:2021` `Tmax`!), `ISO 2768-2` (`→ ISO 22081:2021`), `ISO 2768-1:1989` (`→ ISO 2768:2026` sizes only!), `ISO 128-30/-40/-50` (`→ ISO 128-3:2022`), `ISO 8062-3:2007` (`→ 2023`), `ISO 20457:2018` (`→ 2026`), `ASME Y14.35-2014` (`→ 2025`), `ASME Y14.41-2019` (`→ 2026`)
   - [ ] Part number, revision, material spec + temper, finish spec, mass, scale, sheet `X OF Y`, approvals all populated
   - [ ] Sheet format & line weights legible at reduced print (`A3` / `ANSI B`) — `≥ 2:1` thick:thin contrast, `≥ 3 mm` text
2. **Views, Sections & Canonical Symbols**
   - [ ] Every feature fully defined without mental arithmetic (no missing thickness, depth, radius, or angle)
   - [ ] Ribs, webs, shafts, bolts, nuts, pins, keys left **unhatched** in longitudinal sections (`ISO 128-3:2022`)
   - [ ] Threads use `ISO 6410-1` 3/4-circle convention (or ASME equivalent), center holes `ISO 6411`, welds consistent (`ISO 2553` System A vs B, OR `AWS A2.4`; check throat `a` vs leg `z`!)
3. **GD&T, Fits & Tolerance Stackup**
   - [ ] Functional 3-2-1 Datum Reference Frame (`A-B-C`) — no datums on non-mating surfaces, no missing datum precedence order
   - [ ] Retired `ASME Y14.5-2018` symbols (Concentricity / Symmetry) flagged
   - [ ] Mating clearance hole patterns use Position at MMC (check Worst-Case / fixed-floating math in `mech_calc.py`!)
   - [ ] `ISO 286` fit limits match hole/shaft letters & tolerance bands (verify `H7/g6` vs `H7/h6` vs `H7/p6`, plus `Ⓔ` envelope on ISO drawings!)
   - [ ] Coating/plating allowance stated (`BEFORE` vs `AFTER` finish) for threads, dowel holes, press fits, and datum pads
   - [ ] Worst-case AND RSS 1D/2D stackups pass functional clearance/interference targets across all mating parts
4. **Notes, Surface Texture, Edges & BOM**
   - [ ] `ISO 21920-1:2021` `Ra`/`Rz` realistic for specified process (do not call `Ra 0.2` on milled pocket!) + `Tmax` vs `T16%` confirmed
   - [ ] `ISO 13715:2017` edge signs verified (`+` burr allowed vs `-` break/chamfer!)
   - [ ] No duplicate / conflicting / dangling dimensions; reference dims enclosed in `( )`
   - [ ] Assembly BOM matches exact 3D instance counts, COTS specs complete (standard, grade, length, finish), every balloon unique and linked

---

## C. Redline Deliverable Format

For each finding, report:
`| ID | Severity | Sheet/Zone or Feature | Current Callout / State | Issue & Root Cause (Standard Ref) | Required Fix |`
End with **Disposition:** `APPROVED`, `APPROVED WITH COMMENTS (MINOR only)`, or `REJECT — REVISE & RESUBMIT (BLOCKER/MAJOR open)`.
