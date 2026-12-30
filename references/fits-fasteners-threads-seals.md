# Fits, Fasteners, Threads, Keys & O-Ring Seals Reference

See [ref-oring-gland-and-fits.svg](../resources/ref-oring-gland-and-fits.svg) for visual fit-zone and gland-geometry cross-sections. Pair with [mech_calc.py](../scripts/mech_calc.py) for exact quantitative checks.

---

## 1. `ISO 286-2` Hole-Basis Limit Deviations (µm, `Upper / Lower`)

Always verify whether the drawing uses **ASME Rule #1** (default envelope) or **`ISO 8015`** (add `Ⓔ` per `ISO 14405-1:2025` for guaranteed assembly envelope!).

| Nominal Size (`mm`) | Hole **`H7`** | Shaft **`g6`** (Sliding) | Shaft **`h6`** (Loc. Clear) | Shaft **`k6`** (Transition) | Shaft **`p6`** (Press Fit) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Over 6 to 10** | `+15 / 0` | `-5 / -14` | `0 / -9` | `+10 / +1` | `+24 / +15` |
| **Over 10 to 18** | `+18 / 0` | `-6 / -17` | `0 / -11` | `+12 / +1` | `+29 / +18` |
| **Over 18 to 30** | `+21 / 0` | `-7 / -20` | `0 / -13` | `+15 / +2` | `+35 / +22` |
| **Over 30 to 50** | `+25 / 0` | `-9 / -25` | `0 / -16` | `+18 / +2` | `+42 / +26` |
| **Over 50 to 80** | `+30 / 0` | `-10 / -29` | `0 / -19` | `+21 / +2` | `+51 / +32` |

- **Quick selection:** `H7/g6` = sliding precision guide / spool; `H7/h6` = close locating slip; `H7/k6` = dowel/light-tap transition; `H7/p6` = permanent steel-in-steel press fit (*verify hoop stress on aluminum/thin hubs!*).

---

## 2. `ISO 273` Clearance Holes & Metric Coarse Tap Drills (mm)

| Thread | Pitch (`P`) | Fine (`H12`) | Medium (`H13` Default) | Coarse (`H14`) | Coarse Tap Drill |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **M3** | `0.50` | `3.2` | `3.4` | `3.6` | `2.5` |
| **M4** | `0.70` | `4.3` | `4.5` | `4.8` | `3.3` |
| **M5** | `0.80` | `5.3` | `5.5` | `5.8` | `4.2` |
| **M6** | `1.00` | `6.4` | `6.6` | `7.0` | `5.0` |
| **M8** | `1.25` | `8.4` | `9.0` | `10.0` | `6.8` |
| **M10** | `1.50` | `10.5` | `11.0` | `12.0` | `8.5` |
| **M12** | `1.75` | `13.0` | `13.5` | `14.5` | `10.2` |
| **M16** | `2.00` | `17.0` | `17.5` | `18.5` | `14.0` |

### Fastener Engineering Sanity Rules
- **Minimum Full-Thread Engagement ($L_e$):** Steel-in-steel `≥ 1.0d` (`1.25d` for Grade 10.9/12.9); steel-in-cast-iron `≥ 1.5d`; steel-in-aluminum `≥ 1.5–2.0d` (or Helicoil / Keensert for repeated disassembly!); steel-in-plastics → brass heat-set inserts or thread-forming screws.
- **Hole Edge & Pitch Spacing:** Edge distance `≥ 1.5d` (`2.0d` in thin/soft sheet or shear-loaded lugs); center-to-center pitch `≥ 3.0d` (check hex/socket wrench swing!).
- **Tightening Torque Sanity Estimate:** $T = K \cdot F_p \cdot d$ (`K ≈ 0.20` dry steel, `0.15` lightly oiled, `0.12–0.14` MoS₂/anti-seize; stainless steel always use anti-seize to prevent galling!). Always state torque spec + lubricant condition on assembly drawings.
- **Countersinks:** `90°` for metric (`ISO 10642`), `82°` for inch UTS flat-head screws (mixing them causes poor seating & cracked flanges!).
- **Retaining Rings (`DIN 471` external / `DIN 472` internal):** Model groove diameter, width, sharp abutment face, and edge distance per exact vendor catalog (`Seeger`/`Rotor Clip`), and allow plier-lug assembly clearance!

---

## 3. `DIN 6885-1` Parallel Keys & Keyways (mm)

| Shaft Dia. `d` | Key `b × h` | Shaft Depth `t1` | Hub Depth `t2` |
| :--- | :---: | :---: | :---: |
| **Over 10 to 12** | `4 × 4` | `2.5` | `1.8` |
| **Over 12 to 17** | `5 × 5` | `3.0` | `2.3` |
| **Over 17 to 22** | `6 × 6` | `3.5` | `2.8` |
| **Over 22 to 30** | `8 × 7` | `4.0` | `3.3` |
| **Over 30 to 38** | `10 × 8` | `5.0` | `3.3` |
| **Over 38 to 44** | `12 × 8` | `5.0` | `3.3` |
| **Over 44 to 50** | `14 × 9` | `5.5` | `3.8` |

Note: `t1 + t2 > h` intentionally provides top radial clearance so torque transmits strictly through the side flanks. Keyway tolerance on depth is typically `+0.2 / 0 mm` (verify fit class `N9`/`P9`/`JS9` for width `b`).

---

## 4. `ISO 3601-2:2025` / AS568 Static Radial O-Ring Glands

*Always cross-check specific compound swell, hardness (70/90 Shore A), pressure, and extrusion gap against **Parker O-Ring Handbook ORD 5700** or **ISO 3601-2:2025**.*

| AS568 Series | Actual CS (`mm`) | Static Radial Gland Depth (`mm`) | Groove Width (`mm`, no backup) | Design Checks |
| :--- | :---: | :---: | :---: | :--- |
| **000 Series** (`1/16"`) | `1.78` (`0.070"`) | `1.27 – 1.32` | `2.36` | Squeeze `~25–29%`, fill `~80–84%` |
| **100 Series** (`3/32"`) | `2.62` (`0.103"`) | `2.06 – 2.11` | `3.56` | Squeeze `~19–21%`, fill `~72–74%` |
| **200 Series** (`1/8"`) | `3.53` (`0.139"`) | `2.82 – 2.87` | `4.75` | Squeeze `~19–20%`, fill `~72–73%` |

- **Universal gland rules:** Target **15–30% squeeze** (static; lower `8–20%` dynamic), **≤ 85% groove volume fill** (room for thermal expansion/fluid swell!), **15–20° lead-in chamfer** (prevent pinching/cutting during install), **0.1–0.2 mm bottom/top corner radii**, sealing surface finish **`Ra 0.4–0.8 µm`** (dynamic `Ra 0.2–0.4 µm`), add PTFE backup ring if high pressure + diametral extrusion gap risks nibbling.
