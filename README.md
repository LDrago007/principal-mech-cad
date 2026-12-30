# Principal Mechanical & CAD Engineer (`principal-mech-cad`)

[![CI](https://github.com/LDrago007/principal-mech-cad/actions/workflows/ci.yml/badge.svg)](https://github.com/LDrago007/principal-mech-cad/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/LDrago007/principal-mech-cad)](https://github.com/LDrago007/principal-mech-cad/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python stdlib](https://img.shields.io/badge/Python-3.10%2B%20stdlib-3776AB.svg)](scripts/mech_calc.py)

An engineering **agent skill**, **2026 ISO/ASME reference library**, **vector standards diagrams**, and **pure-Python sanity calculator** built around the workflows of a Principal Mechanical Design Engineer & Chief Drawing Checker.

Covers precision CNC, sheet metal, injection molding, casting, weldments, rotating machinery, and sealed electromechanical assemblies across SolidWorks, AutoCAD, Inventor, Fusion, Creo, NX, CATIA, Onshape, and open-source Build123d / FreeCAD / `ezdxf`.

---

## Visual Reference Previews

| `ASME Y14.5-2018` Third-Angle (`NEMA 23` Bracket) | `ISO 1101:2017 / ISO 128-3:2022` First-Angle (Flanged Housing) |
| :---: | :---: |
| ![Worked NEMA 23 Bracket Drawing](examples/ref-worked-nema23-bracket.svg) | ![Worked Flanged Housing Drawing](examples/ref-worked-flange-drawing.svg) |

| GD&T Feature Control Frame & Symbols | `ISO 286-2` Fits & `ISO 3601-2:2025` O-Ring Gland |
| :---: | :---: |
| ![GD&T Symbols and FCF](resources/ref-gdt-symbols-and-fcf.svg) | ![O-Ring Gland and ISO Fits](resources/ref-oring-gland-and-fits.svg) |

---

## Six Engineering Workflows (`SKILL.md`)

| Mode | Workflow | What It Produces |
| :--- | :--- | :--- |
| **Mode A** | Concept / Text → 3D Model | Design brief, `3-2-1` datums, RMS parametric model hierarchy, COTS lookup, sanity math, STEP PDQ check |
| **Mode B** | Photo / Sketch → 3D Model | Perspective calibration, ellipse foreshortening angle recovery, known-hardware scale anchors, Observed vs. Inferred table |
| **Mode C** | 2D Drawing / PDF → 3D Model | Projection-angle lock (`Method A` vs `Method E`), superseded-standard check, canonical symbol decoding, cross-view verification |
| **Mode D** | 3D Model → Manufacturing Drawing | Single-standard drawing sheet (`ASME` or `ISO`), GD&T Position at MMC, `ISO 286` fits, `ISO 21920-1` roughness, coating notes, BOM |
| **Mode E** | Model & Drawing Lead Checker | Severity-triaged redline report (`BLOCKER` / `MAJOR` / `MINOR`) with root cause, standard citation, and concrete fix |
| **Mode F** | Live Standards & COTS Research | Verification of alloys, coatings, compliance codes, benchmark PMI drawings, and hardware specs |

---

## Quickstart — Mechanical Sanity Calculator (`scripts/mech_calc.py`)

Zero external dependencies — pure Python 3 standard library.

```bash
# ISO 286-2 hole-basis fit limits (6–80 mm, H7 with g6/h6/k6/p6)
python3 scripts/mech_calc.py fit 20 --shaft g6

# 1D Worst-Case & RSS tolerance stackup
python3 scripts/mech_calc.py stackup 50:0.1 -49.5:0.15

# GD&T Position at MMC for fixed or floating fastener patterns
python3 scripts/mech_calc.py fastener-pos --mode fixed --hole-mmc 5.5 --fastener-mmc 5.0

# Bolt tightening torque (T = K * F * d) and minimum thread engagement
python3 scripts/mech_calc.py torque --bolt-d-mm 6 --preload-n 8000 --substrate aluminum

# Sheet metal bend allowance, outside setback, and bend deduction
python3 scripts/mech_calc.py bend --thickness-mm 2.0 --radius-mm 4.0 --angle-deg 90 --k-factor 0.40

# Static radial O-ring squeeze (%) and groove fill (%)
python3 scripts/mech_calc.py oring --cs-mm 3.53 --gland-depth-mm 2.75 --gland-width-mm 4.70

# Differential thermal expansion (CTE in um / (m*K))
python3 scripts/mech_calc.py thermal --length-mm 250 --delta-t-c 60 --cte1 23.6 --cte2 11.7

# Simple rectangular beam bending & solid circular shaft torsion checks
python3 scripts/mech_calc.py beam --type cantilever --load-n 60 --length-mm 65 --b-mm 65 --h-mm 8 --e-gpa 69
python3 scripts/mech_calc.py shaft --torque-nm 25 --d-mm 20 --length-mm 200 --g-gpa 79
```

> **Engineering disclaimer:** `mech_calc.py` is a fast first-principles sanity check only. Always validate production designs against authoritative standards, material/vendor handbooks, and full FEA solvers.

---

## Repository Structure

```text
principal-mech-cad/
├── SKILL.md                                     # Core engineering skill & workflow router
├── scripts/
│   └── mech_calc.py                             # Pure-stdlib engineering calculator (9 subcommands)
├── references/
│   ├── standard-drawings-models-pictures.md     # 2026 editions & superseded-standard traps
│   ├── standards-and-gdt.md                     # ASME Y14.5-2018 (R2024) vs ISO 1101:2017 / GPS
│   ├── fits-fasteners-threads-seals.md          # ISO 286 fits, threads, torque, DIN rings, O-rings
│   ├── dfm-dfa-processes.md                     # CNC, sheet metal, molding, casting, weld, AM, DFA
│   ├── materials-heat-treat-finishes.md         # Alloys, polymers, heat treat, plating/anodize buildup
│   ├── manufacturing-drawings-guide.md          # View layout, dimensioning, BOMs & drawing workflows
│   ├── image-and-drawing-to-3d.md               # Perspective reverse-engineering & 2D-to-3D protocol
│   ├── design-and-drawing-review-checklist.md   # Lead Checker audit checklist
│   └── gemcad-tool-routing.md                   # Optional CAD/ECAD session routing reference
├── resources/
│   ├── ref-projection-symbols.svg               # ISO 5456-2 Method A vs Method E symbols
│   ├── ref-weld-and-thread-symbols.svg          # ISO 2553 / AWS A2.4, ISO 6410-1, ISO 21920-1, ISO 13715
│   ├── ref-gdt-symbols-and-fcf.svg              # Feature Control Frame anatomy & 14 GD&T symbols
│   ├── ref-section-and-line-weights.svg         # ISO 128-2 / ASME Y14.2 line groups & hatching
│   ├── ref-oring-gland-and-fits.svg             # ISO 286-2 fit zones & static O-ring gland
│   ├── design-brief-template.md
│   ├── 3d-design-review-template.md
│   ├── drawing-review-template.md
│   └── drawing-general-notes.md
└── examples/
    ├── worked-examples.md                       # Worked Mode A, B, C & E golden benchmarks
    ├── ref-worked-nema23-bracket.svg            # Sample ASME Third-Angle drawing
    └── ref-worked-flange-drawing.svg            # Sample ISO First-Angle drawing
```

---

## Using as an Agent Skill

Copy or clone this repository into your agent's skills directory as `principal-mech-cad/` so the agent loads `SKILL.md` on mechanical CAD, GD&T, drawing, or DFM review requests and reads only the reference handbook relevant to the active task.

## Standards Note

References are aligned with current 2026 editions where applicable (`ISO 2768:2026`, `ISO 20457:2026`, `ISO 3601-2:2025`, `ASME Y14.35-2025`, `ISO 21920-1:2021`, `ISO 128-3:2022`, `ISO 13715:2017`, `ISO 2553:2019`, and `ASME Y14.5-2018 (R2024)`), explicitly flagging legacy withdrawn standards (`ISO 1302`, `ISO 2768-2`, etc.).

## License

[MIT License](LICENSE) © 2026 Harshith Rai
