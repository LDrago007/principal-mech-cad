# 3D CAD Design Review Template (Lead Checker)

- **Model / Assembly:** `<Name & File Path>` | **Rev:** `<Rev>` | **Checker Date:** `<YYYY-MM-DD>`
- **Confirmed Process / Material:** `<Process / Alloy / Finish>`
- **Standards Baseline:** `<ISO / ASME / VDA 4955 PDQ>`

## 1. Quantitative & PDQ Audit Summary
| Check | Measured / Result | Target | Status (`PASS`/`WARN`/`FAIL`) |
| :--- | :--- | :--- | :--- |
| Watertight B-Rep / Open / Sliver Edges | `<values>` | `0 defects` | `<status>` |
| Static Interference (`mm³`) | `<value>` | `0.00 mm³` | `<status>` |
| Mass / CoG / BBox (`mm`) | `<values>` | `<target>` | `<status>` |
| Baseline Diff (`declared_scope`) | `<delta>` | `No collateral shift` | `<status>` |
| `mech_calc.py` / FEA Minimum FoS | `<FoS & fea_trust>` | `<Target FoS>` | `<status>` |

## 2. Severity-Triaged Findings
| ID | Severity (`BLOCKER`/`MAJOR`/`MINOR`) | Part / Feature | Observation & Root Cause (Std Ref) | Required Fix |
| :--- | :--- | :--- | :--- | :--- |
| `M-01` | `BLOCKER` | `<Part / Face>` | `<Issue + std citation>` | `<Actionable fix>` |

## 3. Unchanged / Passing Components Accounted For
- `<List every part/subassembly checked with no issues — zero silent omissions>`

## 4. Disposition
**`[ ] APPROVED`** | **`[ ] APPROVED WITH COMMENTS (MINOR only)`** | **`[ ] REJECT — REVISE & RESUBMIT`**
