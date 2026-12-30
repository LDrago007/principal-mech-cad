# GemCAD Tool Affinity & Session Routing Guide

Always call `gemcad_status()` first (only pass `include_landscape=True` when scanning a `workspace_dir` or routing across unfamiliar suites).

---

## 1. Routing Priority Order

1. **Open live desktop session or native workspace files:**
   - Call the suite's `*_list_windows_sessions_and_*` tool first (`sw_list_windows_sessions_and_projects`, `autodesk_list_windows_sessions_and_projects`, `nx_*`, `creo_*`, `catia_*`, `allegro_*`).
   - Edit open writable documents **in place** (`attach_live`); use `mode="working_copy"` for closed, locked (`.lck`), or read-only PDM/PLM files.
   - Restore active displayed part, visibility, temporary section cuts, and view state inside `try`/`finally`.
2. **Installed / licensed Pro commercial suites** (matching `recommended_skill_paths` from `gemcad_status()`):
   - Read **only the single matching suite playbook** before calling any mutating domain tool (`sw_*`, `nx_*`, `creo_*`, `autodesk_*`, `catia_*`, `onshape_*`, `allegro_*`, `altium_*`).
   - **Pro commercial simulators first:** Prefer native FEA/CFD/EM/motion solvers (`sw_run_cosmos_fea`, `nx_run_nastran_fea`, `creo_run_simulate_fea`, `ansys_mechanical_or_fluent_run`, `abaqus_or_floefd_run`) over `calculix_gmsh_run_fea` / MuJoCo when licensed.
3. **Zero-license open-source (`gemcad-opensource`):**
   - `Build123d` / `CadQuery` / `FreeCAD` / `OpenSCAD` / `ezdxf` / `KiCad` / `Ngspice` / `CalculiX + Gmsh` / `MuJoCo` / `Blender`.
   - **Never silently substitute open-source** when the user explicitly asked for a commercial desktop suite or when a paired Windows Pro workstation is configured (`ask_user_before_opensource=true`).

---

## 2. Verification, COTS & Viewer Loop

| Task | Preferred GemCAD Tool | Safety / Quality Rule |
| :--- | :--- | :--- |
| **Inspect bbox / features / faces / BOM** | `gemcad_query_model_db` | Faster & safer than ad-hoc native scripts; confirm tight clearances with native kernels |
| **Catch unintended edits across parts** | `gemcad_query_model_db(action="pin_baseline" \| "diff")` | Pass `declared_scope=[...]` and flag collateral moves/volume changes |
| **Neutral STEP PDQ / DFM check** | `gemcad_check_step` | Leave `process` omitted (`'general'`) unless manufacturing process is confirmed; triage `blatant_defect` vs `borderline_nuanced` |
| **Interactive 3D / 2D / Sim inspection** | `gemcad_viewer_open(..., compare_with=<baseline.step>)` | Fast read-only viewport + 3-way B-Rep visual diff (never a Pro authoring substitute!) |
| **COTS hardware & datasheets** | `cots_search_and_fetch_part(batch_parts=[...])` or `maker_cots` | Batch multi-part lookups; never scrape/bypass distributor CAPTCHAs |
| **API / kernel error recovery** | `cad_api_lookup(suite, query)` | Check documented signatures before retrying a failed CAD call |
| **API keys / tokens (Onshape, PLM, etc.)** | `gemcad_manage_secrets` | Never ask users to paste tokens/secrets in chat! |

---

## 3. Hard Safety Rules

- Never use shell commands (`tasklist`, `Get-Process`, `dir`, `where`, `reg query`) to hunt for CAD apps, licenses, or open tabs.
- Never run bare `python` on Windows inside `run_command` (Windows Store stub) — use `py -3` or `& "$env:USERPROFILE\.gemini\antigravity\plugin_data\cad\venv\Scripts\python.exe"` only for local helper scripts like `mech_calc.py`.
- Never read `~/.gemini/config/*` directly.
- Never kill/close running CAD apps or pre-existing tabs (`taskkill`, `Stop-Process`, `CloseAllDocuments`).
- Never substitute image-generation models for CAD geometry or viewport renders.
