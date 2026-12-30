# Materials, Heat Treatments, Galvanic Compatibility & Finishes

*Always cross-check exact alloy/temper certification specs (`ASTM`, `EN`, `AMS`, `ISO`) and supplier datasheets for critical load, fatigue, temperature, or medical/food-contact designs.*

---

## 1. Quick-Reference Engineering Materials (Typical Room-Temp Properties)

| Material (Grade / Temper) | Density (`g/cm³`) | `E` (`GPa`) | Yield `Sy` (`MPa`) | Ultimate `Su` (`MPa`) | `CTE` (`µm/m·K`) | Best Fit / Watch-Out |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Al 6061-T6** | `2.70` | `69` | `~276` | `~310` | `23.6` | CNC housings/brackets; welds drop HAZ strength ~40% (re-age if critical!) |
| **Al 7075-T6** | `2.81` | `71.7` | `~503` | `~572` | `23.6` | High-strength aero/structural; poor weldability & stress-corrosion sensitivity |
| **Al 5052-H32** | `2.68` | `70` | `~193` | `~228` | `23.8` | Sheet metal bending & marine resistance (preferred over 6061 for bends!) |
| **Mild Steel (1018 / S235)** | `7.87` | `205` | `~235–370` | `~400–440` | `12.0` | Frames, weldments, cheap brackets; requires paint/zinc/plating |
| **Alloy Steel (4140 QT)** | `7.85` | `205` | `~655–1000+` | `~850–1100+` | `12.3` | Shafts, gears, high-stress axles (specify hardness HRC!) |
| **Stainless 304 / 316L** | `7.93–8.00` | `193` | `~205–290` | `~505–580` | `16.0–17.3` | Corrosion resistance (`316L` chloride/marine); **galls easily** — use anti-seize! |
| **Stainless 17-4 PH (H900)** | `7.80` | `196` | `~1170` | `~1310` | `10.8` | Precision corrosion-resistant shafts/pins/valves |
| **Ti-6Al-4V (Grade 5)** | `4.43` | `114` | `~880` | `~950` | `8.6` | High specific strength, medical/aero; poor thermal conductivity (expensive CNC) |
| **Brass C36000** | `8.50` | `97` | `~310` | `~400` | `20.5` | Bushings, fittings, free-machining valve bodies |
| **POM / Delrin (Acetal)** | `1.41` | `2.8–3.1` | `~65–70` | `~68–72` | `~110` | Low-friction machined gears/bushings; **cannot bond easily**, avoid strong acids |
| **PA66 + 30% GF (Nylon)** | `1.36` | `8.5–9.5` | `~160–180` | `~160–180` | `~25–30` (flow) | High-stiffness molded housings; **hygroscopic** (swells/softens with moisture!) |
| **PC (Polycarbonate)** | `1.20` | `2.3` | `~60–65` | `~65–70` | `~68` | Impact-resistant enclosures/guards; stress-cracks in hydrocarbons/solvents! |
| **PEEK** | `1.31` | `3.6–4.0` | `~95–100` | `~100` | `~47` | High-temp (`250°C` continuous), wear, aerospace/medical |

> **Thermal mismatch check:** At `ΔT = 80°C` over `500 mm`, Al (`23.6`) vs steel (`12.0`) differs by `0.46 mm`! Slot bolted joints or verify thermal stress via `mech_calc.py`.

---

## 2. Heat Treatments & Surface Coatings — Dimensional Buildup Rules

**CRITICAL DRAWING RULE:** Always note whether dimensions and threads apply **BEFORE** or **AFTER** coating!

| Finish / Process | Typical Total Thickness | Dimensional Change / Side | Key Design Notes |
| :--- | :---: | :---: | :--- |
| **Type II Clear / Color Anodize** (`MIL-PRF-8625`) | `5 – 25 µm` | `~50%` buildup (`~3–12 µm`/side) | Non-conductive! Mask grounding pads & tight bearing bores (`H7`!). |
| **Type III Hard Anodize** (`MIL-PRF-8625`) | `25 – 50 µm` | `~50%` buildup (`~12–25 µm`/side) | High wear resistance; mask threads/dowels or oversize before coating! Lowers fatigue strength slightly. |
| **Chromate Conversion** (Alodine / Chem Film) | `< 1 µm` | Negligible | **Electrically conductive** corrosion protection (great under gaskets/EMC seals). |
| **Electroless Nickel (EN)** | `10 – 50 µm` | **100% outward** (uniform!) | Uniform even inside blind bores; masks threads if thick. |
| **Zinc Plate (Steel)** | `5 – 12 µm` | **100% outward** (`+5–12 µm`/side) | Bake after plating (`> 10.9` / `> 32 HRC`) to prevent **hydrogen embrittlement**! |
| **Hard Chrome** | `25 – 150 µm` | **100% outward** (grind after!) | Hydraulic rods/wear shafts; specify base grind + finish grind after chrome. |
| **Powder Coat / E-Coat** | `50 – 120 µm` (PC) / `15–30 µm` (E) | **100% outward** | **MUST mask** threads, datum pads, grounding studs, and slip/press fits! |
| **Passivation (SS)** (`ASTM A967` / `AMS 2700`) | `0 µm` | Zero | Removes free iron after machining/welding stainless steel. |

---

## 3. Galvanic Compatibility Quick Matrix (Wet / Marine / Outdoor!)

Avoid direct bare electrical contact between materials far apart on the galvanic series (**anode corrodes sacrificially**!):
- **High-risk pairs to isolate:** Bare Aluminum / Magnesium / Zinc-plated steel in direct contact with **Carbon Fiber (CFRP)**, **Copper/Brass**, **Stainless 304/316**, or **Titanium**.
- **Mitigation:** Anodize/coat aluminum + use nylon/PTFE isolating washers & sleeves + wet-install marine sealant (`Duralac` / polysulfide) on stainless fasteners in aluminum + maximize anode area vs cathode area (never small Al rivet in big SS plate!).
