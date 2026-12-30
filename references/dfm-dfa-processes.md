# DFM & DFA Quantitative Process Guidelines

Apply only the rules matching the confirmed manufacturing process. Never enforce FDM rules on CNC or molding rules on sheet metal.

---

## 1. CNC Milling & Turning
- **Internal pocket corner radii:** Always `≥ 1/3` pocket depth (prefer standard endmill radii: `R1.5`, `R2.0`, `R3.0`, `R4.0`, `R6.0 mm`); never leave sharp 90° vertical internal corners. Add dogbone/T-bone reliefs only when a rectangular insert must seat flush.
- **Pocket depth / thin walls:** Keep depth `≤ 4×` endmill diameter (max `6×` with chatter risk); minimum aluminum wall `≥ 0.8–1.0 mm` (prefer `≥ 1.5–2.0 mm`), steel `≥ 0.8 mm`, machined plastics `≥ 1.5 mm`.
- **Hole aspect ratio & access:** Drill depth `≤ 4–5×` dia. standard (`10×` peck/gun drill increases cost); ensure vertical spindle entry perpendicular to hole mouth; avoid interrupting flat faces with partial holes.
- **Turning:** Add `DIN 509` relief undercut or generous shoulder fillet at ground/mated faces; include `ISO 6411` center holes on long slender shafts (`L/D > 3–4`); break sharp edges (`ISO 13715:2017`).
- **Setup count:** Consolidate features along 2–3 orthogonal setups; add datum pads for soft-jaw clamping and CMM probing.

## 2. Sheet Metal (Laser / Turret Punch / Press Brake)
- **Bend radius (`R_in`):** Minimum inside radius `≥ 1.0 × T` for mild steel/5052-H32 Al (`6061-T6` cracks tightly — use `≥ 2–3× T` or choose `5052-H32`!).
- **Feature-to-bend clearance:** Hole edge to bend tangent `≥ 2.5× T + R_in` (slots `≥ 4× T + R_in`) to prevent ovalization during bending.
- **Minimum flange length:** `≥ 4× T` (depends on press-brake V-die opening `V ≈ 6–8× T`).
- **Bend reliefs:** Width `≥ T` (prefer `≥ 1.5 mm`), depth `≥ T + R_in` past tangent line.
- **K-factor & flat pattern:** Typical `K ≈ 0.33–0.44` (air bending mild steel/Al; confirm exact tooling table with fabricator!). Include bend table (angle, direction UP/DOWN, radius, order) on the drawing.
- **PEM / clinch hardware:** Specify exact series (e.g., `CLS-M4-2`), minimum sheet thickness, and edge-to-centerline clearance.

## 3. Injection Molding (`ISO 20457:2026`)
- **Uniform nominal wall thickness:** Typically `1.0–3.5 mm` (keep transitions `≤ 1.25×` via tapered ramps to prevent sink marks, voids, and warpage).
- **Ribs & gussets:** Base thickness `0.5–0.6×` nominal wall (`0.4×` for glossy/cosmetic ABS/PC!), height `≤ 3×` wall, root fillet `0.25–0.5×` wall, spacing `≥ 2×` wall.
- **Draft angle:** `≥ 1.0°` per side on untextured cores/cavities (`0.5°` min short shutoffs); add **`+1.0°` per `0.025 mm` (`0.001"`) of EDM/mold texture depth**!
- **Bosses:** OD `≈ 2.0–2.5×` screw/insert OD; core out thick walls and connect via thin ribs rather than thickening floor.
- **Undercuts / parting line:** Avoid side-actions/lifters unless justified — use pass-through core holes for snap-fits! Keep cosmetic Class-A faces free of ejector pin marks and gates.

## 4. Castings (`ISO 8062-3:2023`: Sand & Die Casting)
- **Wall thickness & fillets:** Sand Al `≥ 4–5 mm`, iron `≥ 5 mm`; HPDC Al/Zn `≥ 1.5–3.0 mm`. Generous internal/external fillets (`≥ 0.5–1.0×` wall) eliminate hot tears and shrinkage porosity.
- **Draft & machining allowance:** Die casting `1–2°` external / `2–3°` internal cores; sand casting `2–5°`. Add explicit machining stock (`1–3 mm` die / `3–6 mm` sand per `ISO 8062-3:2023` MMA grades) on datum pads, bearing bores, and gasket faces.
- **Datum targets:** Cast unmachined surfaces require 3-2-1 datum targets (`A1–A3`, `B1–B2`, `C1`) placed clear of parting lines and flash.

## 5. Weldments (`AWS A2.4:2020` / `ISO 2553:2019`)
- Design for **downhand/flat weld access** and MIG/TIG torch clearance; balance welds symmetrically about neutral axis to minimize distortion.
- Avoid placing machined bearing seats adjacent to heavy un-stress-relieved welds (**stress-relief anneal → finish machine**!).
- Distinguish ISO fillet **throat (`a`)** vs **leg (`z`)**: `z ≈ 1.414 × a`.

## 6. Additive Manufacturing (`FDM`, `SLA`, `SLS`, `DMLS`)
- **FDM:** Nozzle `0.4 mm` typical; wall `≥ 1.2 mm` (3 perimeters), overhang `≤ 45°`, self-supporting teardrop/chamfer horizontal holes, horizontal clearance `0.2–0.3 mm` slip / `0.15 mm` press (tune by printer!). Account for Z-anisotropy (`30–60%` weaker interlayer tension!).
- **SLA / SLS / DMLS:** Minimum wall `0.8–1.0 mm` (`SLS` powder escape holes `≥ Ø3–5 mm` on hollow parts); `DMLS` stress-relief plate & post-CNC allowances on mating datums/threads.

## 7. Design for Assembly (DFA)
- Minimize part count, standardize fastener sizes (`1–2` hex-key sizes across an entire assembly!), add **poka-yoke** asymmetric locating pins, lead-in chamfers (`15–30°`), single-direction top-down assembly, and **verified hand/tool swing clearance**.
