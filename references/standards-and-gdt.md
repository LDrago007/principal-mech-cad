# Standards & GD&T Reference (`ASME Y14.5-2018 (R2024)` vs `ISO 1101:2017 / GPS`)

Never mix ASME and ISO rules on the same drawing without an explicit override note. See [ref-gdt-symbols-and-fcf.svg](../resources/ref-gdt-symbols-and-fcf.svg) and [ref-projection-symbols.svg](../resources/ref-projection-symbols.svg).

---

## 1. ASME vs ISO Fundamental Conflicts (Check FIRST!)

| Rule / Concept | ASME Y14.5-2018 (R2024) | ISO 1101:2017 / ISO 8015:2011 | Impact If Confused |
| :--- | :--- | :--- | :--- |
| **Default Size vs Form Coupling** | **Rule #1 (Envelope Principle)**: Perfect form at MMC required by default | **Independence Principle**: Size and form are independent unless `Ⓔ` (`ISO 14405-1:2025`) is specified | Cylindrical pin could bind in mating bore if ISO drawing omits `Ⓔ` |
| **Projection Angle** | **Third-Angle** (`ASME Y14.3-2012 (R2024)`) | **First-Angle** common in Europe/Asia (`ISO 5456-2` Method E) | Every side/top view mirrored upside-down |
| **Retired Symbols** | **Concentricity** & **Symmetry** retired in 2018 (use Position / Profile / Runout) | Still active in `ISO 1101:2017` | Rejects/confused CMM programming across regions |
| **Default Linear/Angular General Tol.** | Explicit title-block decimal tolerances (`.X`, `.XX`, `.XXX`) | `ISO 2768:2026` (sizes only) + `ISO 22081:2021` (general geometrical) | Legacy `ISO 2768-2` (`H/K/L`) & pre-2026 `-1` scope traps |
| **Surface Texture Acceptance Rule** | `ASME B46.1` (default evaluation rules) | `ISO 21920-1:2021`: **Max rule (`Tmax`)** default (legacy `ISO 1302` 16% rule requires explicit `T16%`) | Single peak fails inspection under ISO 21920-1 |
| **Weld Symbol Reference Line** | `AWS A2.4:2020`: single line, below=arrow, above=other | `ISO 2553:2019`: **System A** (solid+dashed) OR **System B** (single line) | Welds placed on wrong side of joint |
| **Decimal Marker & Units** | Period `.` (inches default; no leading zero for `< 1 in`, e.g. `.250`) | Comma `,` or period `.` (`mm` default; leading zero mandatory, e.g. `0.25`) | `10x` / `25.4x` drafting mistakes |

---

## 2. GD&T Symbols & Datum Reference Frame (`3-2-1` Rule)

1. **Form (no datum allowed):** Straightness, Flatness, Circularity, Cylindricity
2. **Profile (datum optional):** Profile of a Line, Profile of a Surface (note `UZ` unequal bilateral modifier!)
3. **Orientation (datum required; also controls form):** Perpendicularity, Angularity, Parallelism
4. **Location (datum required):** Position (`⌖`), *(Concentricity `◎` & Symmetry `≡` — ISO only; retired in ASME Y14.5-2018)*
5. **Runout (datum axis required):** Circular Runout (`↗`), Total Runout (`↗↗`)

**3-2-1 Datum Reference Frame (`A-B-C`):**
- **Primary Datum `A`** (3 contact points): Largest/most stable seating face — locks 1 translation + 2 rotations (`3 DOF`).
- **Secondary Datum `B`** (2 contact points): Edge, bore, or shoulder perpendicular to `A` — locks 1 translation + 1 rotation (`2 DOF`).
- **Tertiary Datum `C`** (1 contact point): Stop face, pin, or slot — locks remaining 1 translation (`1 DOF`).

**Virtual Condition & Hole Pattern Position (`MMC`):**
- **Floating Fastener** (clearance holes in both parts): $T = H_{MMC} - F_{MMC}$
- **Fixed Fastener** (clearance hole in one part, threaded hole in mating part): $T = \frac{H_{MMC} - F_{MMC}}{2}$ (split equally, or bias slightly toward the tapped part for tap drill wander!)

---

## 3. General Tolerances — `ISO 2768:2026` (Sizes) & `ISO 22081:2021`

> **2026 Scope Trap:** `ISO 2768:2026` withdrew `ISO 2768-1:1989` and narrowed scope **strictly to linear and angular sizes** (diameters, widths, wall thicknesses, angles). Distances, chamfers, and external radii are no longer automatically governed by `ISO 2768:2026` — specify them explicitly or via `ISO 22081:2021`. `ISO 2768-2:1989` (`H`, `K`, `L`) is **withdrawn** and replaced by `ISO 22081:2021`.

**Linear Size Deviations (`± mm`, `ISO 2768` classes `f`, `m`, `c`, `v`):**

| Nominal Size Range (mm) | `f` (Fine) | `m` (Medium) | `c` (Coarse) | `v` (Very Coarse) |
| :--- | :---: | :---: | :---: | :---: |
| `0.5` up to `3` | `±0.05` | `±0.1` | `±0.2` | — |
| Over `3` up to `6` | `±0.05` | `±0.1` | `±0.3` | `±0.5` |
| Over `6` up to `30` | `±0.1` | `±0.2` | `±0.5` | `±1.0` |
| Over `30` up to `120` | `±0.15` | `±0.3` | `±0.8` | `±1.5` |
| Over `120` up to `400` | `±0.2` | `±0.5` | `±1.2` | `±2.5` |
| Over `400` up to `1000` | `±0.3` | `±0.8` | `±2.0` | `±4.0` |

**Angular Size Deviations (`shorter side length`, mm):**

| Shorter Side Length (mm) | `f` & `m` | `c` | `v` |
| :--- | :---: | :---: | :---: |
| Up to `10` | `±1°` | `±1°30'` | `±3°` |
| Over `10` up to `50` | `±30'` | `±1°` | `±2°` |
| Over `50` up to `120` | `±20'` | `±30'` | `±1°` |
| Over `120` up to `400` | `±10'` | `±15'` | `±30'` |
| Over `400` | `±5'` | `±10'` | `±20'` |

**Legacy Chamfer / External Radius Reference (explicitly note on new drawings!):** `0.5–3 mm`: `±0.2` (`f/m`), `±0.4` (`c/v`); `>3–6 mm`: `±0.5` (`f/m`), `±1.0` (`c/v`); `>6 mm`: `±1.0` (`f/m`), `±2.0` (`c/v`).

---

## 4. Surface Texture (`ISO 21920-1:2021`, Replaces `ISO 1302`)

Typical process bands (actual values depend on feed, speed, tool condition, and alloy; `Rz` is typically `4x–7x Ra` for machined surfaces, **never** rely on a fixed conversion ratio).

| Manufacturing Process | Typical `Ra` (µm) | Typical `Ra` (µin) | Typical `Rz` (µm) | Legacy `N`-Grade Ref |
| :--- | :---: | :---: | :---: | :---: |
| **Sand Casting** | `12.5 – 25.0+` | `500 – 1000+` | `50.0 – 150.0+` | `N10 – N11` |
| **Die Casting (Al/Zn)** | `0.8 – 3.2` | `32 – 125` | `3.2 – 15.0` | `N6 – N8` |
| **EDM (Sink / Wire)** | `0.4 – 6.3` | `16 – 250` | `2.0 – 25.0` | `N5 – N9` |
| **Milling (Roughing)** | `3.2 – 12.5` | `125 – 500` | `15.0 – 50.0` | `N8 – N10` |
| **Milling (Finishing)** | `0.8 – 3.2` | `32 – 125` | `4.0 – 15.0` | `N6 – N8` |
| **Turning (Roughing)** | `3.2 – 12.5` | `125 – 500` | `12.0 – 50.0` | `N8 – N10` |
| **Turning (Finishing)** | `0.4 – 1.6` | `16 – 63` | `2.0 – 8.0` | `N5 – N7` |
| **Grinding (Surface / Cyl.)** | `0.1 – 1.6` | `4 – 63` | `0.8 – 6.3` | `N3 – N7` |
| **Lapping / Honing** | `0.025 – 0.8` | `1 – 32` | `0.2 – 3.0` | `N1 – N6` |

- **Critical ISO 21920-1 rule:** Default acceptance is **`Tmax`** (zero readings may exceed the limit). Specify `T16%` explicitly only when legacy 16% acceptance is intended.
- **Edge Conditions (`ISO 13715:2017`):** `+0.2` allows up to `0.2 mm` excess material/burr; `-0.2` permits up to `0.2 mm` material removal/chamfer. Always verify sign direction on sealing faces and bearing shoulders!

---

## 5. Welding Symbols (`AWS A2.4:2020` vs `ISO 2553:2019`)

See [ref-weld-and-thread-symbols.svg](../resources/ref-weld-and-thread-symbols.svg).
- **`ISO 2553:2019 System A`:** Dual line (solid + dashed). Weld on **solid line** = arrow side; weld on **dashed line** = other side.
- **`ISO 2553:2019 System B`:** Single line. Weld **below** = arrow side; **above** = other side.
- **`AWS A2.4:2020`:** Single line (same placement as ISO System B). Vertical leg of fillet weld triangle is **always on the left**. Put WPS/process/spec in optional tail.
- **Never** mix System A and System B on the same drawing, and check whether fillet size is leg length `a`/`z` (`ISO`: `z` = leg, `a` = throat — `z ≈ 1.414 × a`! Getting `a` vs `z` backwards oversizes or undersizes welds by `41%`!).
