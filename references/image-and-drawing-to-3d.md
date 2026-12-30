# Image, Sketch & 2D Drawing to 3D Reconstruction Protocol

Use this handbook for **Mode B** (photos, screenshots, product pictures, hand sketches) and **Mode C** (2D engineering drawings, blueprints, PDFs, DXFs). Pair with [standard-drawings-models-pictures.md](./standard-drawings-models-pictures.md) for verified hardware scale anchors and canonical symbols.

---

## Part 1 — Mode B: Uploaded Photo / Picture / Sketch -> 3D Model

### Step 1: Classify Projection & Camera Distortion
- **Check parallel lines:**
  - Parallel lines stay parallel → orthographic or axonometric (`ISO 5456-3`, e.g., CAD isometric screenshot at `30°/30°`).
  - Parallel lines converge → perspective photo (`1-point`, `2-point`, or `3-point`). **Do not** measure pixel lengths across different depths directly.
- **Recover circular tilt angle from ellipse foreshortening:**
  - Measure major axis $a$ and minor axis $b$ of a circular hole, boss, or flange.
  - Viewing tilt relative to the circle plane: $\theta = \arcsin(b / a)$ (`b = a` → straight-on).
  - Beware wide-angle smartphone distortion near image edges — anchor ratios near the frame center whenever possible.

### Step 2: Lock a Known Physical Scale Anchor
Choose the highest-confidence visible anchor (rank order):
1. User-supplied overall envelope (`L × W × H`) or datum dimension.
2. Standard electromechanical mounting interface (`NEMA 17/23/34`, `DIN rail 35 mm`, PCB mounting pattern, `USB-C` / `RJ45` cutout).
3. Standard fasteners (`ISO 4762` SHCS head OD `dk` / height `k`, hex socket `s`) or bearings (`ISO 15` `608`, `6201`, `6204`, `6205`).
4. Human-scale/material cues only as last resort (and flag scale confidence as **LOW**).

### Step 3: Build the Observed vs Inferred Table (Before Modeling!)
Explicitly present a compact table separating:
- **Directly Observed:** Silhouette, rib count, boss locations, hole pattern symmetry, draft/fillet style, surface texture cues (machined toolmarks vs molded matte vs bent sheet metal).
- **Inferred (Assumptions):** Hidden backside geometry, wall thickness, internal pocket floor thickness, draft angles, thread sizes, material & finish.
- **Questions for User (if high-impact):** Hidden mating interfaces, exact load/IP rating, bolt grades, sealing O-rings.

### Step 4: Parametric RMS Build & Side-by-Side Visual Overlay
1. Encode every estimated dimension as a **named parameter** (so updating one scale anchor scales the whole part cleanly).
2. Follow RMS order: `Datums -> Base Volume -> Bosses/Pockets/Ribs -> Holes/Cutouts -> Fillets/Chamfers/Draft`.
3. Render a **matching camera angle** + **4-view orthographic** + **quarter cross-section** (using native CAD or `gemcad_viewer_open`).
4. Compare side-by-side against the source picture with `read_file`: verify silhouette aspect ratios, rib-to-wall thickness ratios, fillet radius continuity, flange edge margins, and fastener proportions. Iterate until visually aligned.

---

## Part 2 — Mode C: 2D Engineering Drawing / Blueprint / PDF -> 3D Model

### Step 1: Title Block Lock (Do NOT Sketch Until Complete!)
Extract and record every item before building geometry:
- **Projection Symbol:** Verify visually against [ref-projection-symbols.svg](../resources/ref-projection-symbols.svg) — **Third-Angle (`ASME / ISO Method A`)** (small end faces circles) vs **First-Angle (`ISO Method E`)** (large end faces circles). *One wrong guess mirrors the entire part!*
- **Units & Sheet Standard:** `mm` vs `in`; `ISO 5457` (A0–A4) vs `ASME Y14.1-2020` (ANSI A–E).
- **Active Standards & Editions:** `ASME Y14.5-2018` vs `ISO 1101:2017`; `ISO 2768:2026` (sizes only!) vs legacy `ISO 2768-1/-2` / `ISO 22081:2021`; `ISO 21920-1:2021` (`Tmax`) vs legacy `ISO 1302` (`16%`); `ISO 8062-3:2023` (casting); `ISO 20457:2026` (plastic).
- **General Notes:** `ALL UNSPECIFIED FILLETS R...`, `BREAK SHARP EDGES` / `ISO 13715` (`+`/`-`), sheet metal K-factor/bend radius, material, temper/heat treat, finish/coating pre- vs post-plating note, target mass (if listed — gold-standard sanity check!).

### Step 2: Canonical Symbol Pre-Pass (Avoid False Geometry!)
Scan every view using [ref-weld-and-thread-symbols.svg](../resources/ref-weld-and-thread-symbols.svg) and [ref-section-and-line-weights.svg](../resources/ref-section-and-line-weights.svg):
- **`ISO 6410-1` 3/4-circle:** Thread root (external) or nominal OD (internal) — **not** an interrupted groove or arc slot!
- **`ISO 128-3:2022` Unhatched Longitudinal Features:** Ribs, webs, gussets, spokes, shafts, bolts, pins, and keys cut lengthwise appear **unhatched** inside section views — **not** cutouts or air gaps!
- **`ISO 6411` Center Holes / `ISO 2162` Springs / `ISO 8826` Bearings:** Decode designation strings and look up exact envelope dimensions.
- **`ISO 2553` System A vs B / `AWS A2.4`:** Verify weld arrow-side vs other-side and throat (`a`) vs leg (`z`) size.
- **Hidden Lines & Phantom Lines:** Confirm blind vs through holes, internal undercuts, and alternate/mating envelopes.

### Step 3: Cross-Reference Every View & Resolve Target Dimensions
1. Reconcile **Front ↔ Top ↔ Side ↔ Section A-A ↔ Detail B ↔ Aux View** (every feature must align cleanly along projection rays).
2. Flag **contradictory, missing, or over-constrained dimensions** immediately (e.g., chain sums disagreeing with overall dimension, symmetric features missing `SYM` / datum).
3. Explicitly choose modeling target:
   - **Nominal** (standard for design intent & COTS mating) vs **Mean-of-Tolerance** (required for asymmetric fits like `H7/g6` before CAM/CMM export or tolerance-worst-case checks). State choice explicitly!

### Step 4: Quantitative & Orthographic Sign-Off
- Verify 3D bounding box `(X × Y × Z)` matches overall drawing dimensions.
- Verify computed mass (`volume × density`) against title-block mass if given (target `< 2%` delta; investigate any larger gap — missing pocket, wrong wall, wrong alloy!).
- Generate matching orthographic wireframe/hidden-line views + identical section planes and inspect with `read_file` against the source blueprint.
- Export `.step` (`AP242`), verify via `gemcad_check_step` (zero open/non-manifold edges, valid B-Rep).
