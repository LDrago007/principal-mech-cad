#!/usr/bin/env python3
"""Pure-stdlib first-principles mechanical engineering sanity calculator.

Supports ISO 286-2 hole-basis fits (6-80 mm, H7/g6/h6/k6/p6), 1D Worst-Case/RSS
stackups, GD&T fixed/floating fastener Position at MMC, bolt torque & engagement,
sheet-metal bend deduction, static radial O-ring squeeze/fill, differential
thermal expansion, cantilever/simply-supported beam, and solid shaft torsion.

Note: Sanity-check calculator only — verify critical designs with authoritative
standards, vendor handbooks, and native commercial/open-source FEA solvers.
"""

from __future__ import annotations

import argparse
import json
import math
import sys

# ISO 286-2 deviations in microns (upper, lower) for hole H7 and shafts g6/h6/k6/p6.
ISO286_BANDS = [
    (6.0, 10.0, {"H7": (15, 0), "g6": (-5, -14), "h6": (0, -9), "k6": (10, 1), "p6": (24, 15)}),
    (10.0, 18.0, {"H7": (18, 0), "g6": (-6, -17), "h6": (0, -11), "k6": (12, 1), "p6": (29, 18)}),
    (18.0, 30.0, {"H7": (21, 0), "g6": (-7, -20), "h6": (0, -13), "k6": (15, 2), "p6": (35, 22)}),
    (30.0, 50.0, {"H7": (25, 0), "g6": (-9, -25), "h6": (0, -16), "k6": (18, 2), "p6": (42, 26)}),
    (50.0, 80.0, {"H7": (30, 0), "g6": (-10, -29), "h6": (0, -19), "k6": (21, 2), "p6": (51, 32)}),
]

ENGAGEMENT_FACTORS = {
    "steel": 1.0,
    "steel_high_grade": 1.25,
    "cast_iron": 1.5,
    "aluminum": 2.0,
}


def cmd_fit(args: argparse.Namespace) -> dict:
    d = args.diameter
    if not (6.0 < d <= 80.0):
        raise ValueError("Nominal diameter must be in (6, 80] mm for built-in ISO 286-2 table.")
    for lo, hi, table in ISO286_BANDS:
        if lo < d <= hi:
            if args.hole not in table or args.shaft not in table:
                raise ValueError(f"Supported classes: hole=H7, shaft={list(table.keys())[1:]}")
            h_hi, h_lo = table[args.hole]
            s_hi, s_lo = table[args.shaft]
            max_clr_um = h_hi - s_lo
            min_clr_um = h_lo - s_hi
            if min_clr_um >= 0:
                fit_type = "clearance"
            elif max_clr_um <= 0:
                fit_type = "interference"
            else:
                fit_type = "transition"
            return {
                "nominal_mm": d,
                "designation": f"{args.hole}/{args.shaft}",
                "hole_um": [h_lo, h_hi],
                "shaft_um": [s_lo, s_hi],
                "hole_limits_mm": [round(d + h_lo / 1000.0, 4), round(d + h_hi / 1000.0, 4)],
                "shaft_limits_mm": [round(d + s_lo / 1000.0, 4), round(d + s_hi / 1000.0, 4)],
                "min_clearance_um": min_clr_um,
                "max_clearance_um": max_clr_um,
                "fit_type": fit_type,
                "note": "Negative clearance = interference. Add (E) envelope on ISO drawings.",
            }
    raise ValueError("Diameter out of range.")


def cmd_stackup(args: argparse.Namespace) -> dict:
    # Each term format: nominal:tol (signed nominal, positive bilateral tol)
    mean = 0.0
    wc = 0.0
    rss_sq = 0.0
    parsed = []
    for raw in args.terms:
        nom_s, tol_s = raw.split(":")
        nom = float(nom_s)
        tol = abs(float(tol_s))
        mean += nom
        wc += tol
        rss_sq += tol * tol
        parsed.append({"nominal": nom, "tol": tol})
    rss = math.sqrt(rss_sq)
    return {
        "terms": parsed,
        "mean_mm": round(mean, 4),
        "worst_case_tol_mm": round(wc, 4),
        "worst_case_range_mm": [round(mean - wc, 4), round(mean + wc, 4)],
        "rss_tol_mm": round(rss, 4),
        "rss_range_mm": [round(mean - rss, 4), round(mean + rss, 4)],
    }


def cmd_fastener_pos(args: argparse.Namespace) -> dict:
    clearance = args.hole_mmc - args.fastener_mmc
    if clearance < 0:
        raise ValueError("Hole MMC must be >= fastener MMC.")
    if args.mode == "floating":
        t = clearance
    else:
        t = clearance / 2.0
    return {
        "mode": args.mode,
        "hole_mmc_mm": args.hole_mmc,
        "fastener_mmc_mm": args.fastener_mmc,
        "position_tol_mmc_each_mm": round(t, 4),
        "formula": "T = H_mmc - F_mmc" if args.mode == "floating" else "T = (H_mmc - F_mmc) / 2",
    }


def cmd_torque(args: argparse.Namespace) -> dict:
    # T = K * F * d (N*m when F in N, d in mm -> divide by 1000)
    t_nm = args.k_factor * args.preload_n * (args.bolt_d_mm / 1000.0)
    factor = ENGAGEMENT_FACTORS[args.substrate]
    return {
        "bolt_d_mm": args.bolt_d_mm,
        "preload_n": args.preload_n,
        "k_factor": args.k_factor,
        "torque_nm": round(t_nm, 3),
        "substrate": args.substrate,
        "min_engagement_mm": round(args.bolt_d_mm * factor, 2),
        "edge_dist_min_mm": round(args.bolt_d_mm * 1.5, 2),
        "pitch_min_mm": round(args.bolt_d_mm * 3.0, 2),
    }


def cmd_bend(args: argparse.Namespace) -> dict:
    angle_rad = math.radians(args.angle_deg)
    ba = angle_rad * (args.radius_mm + args.k_factor * args.thickness_mm)
    ossb = math.tan(angle_rad / 2.0) * (args.radius_mm + args.thickness_mm)
    bd = 2.0 * ossb - ba
    return {
        "thickness_mm": args.thickness_mm,
        "inside_radius_mm": args.radius_mm,
        "angle_deg": args.angle_deg,
        "k_factor": args.k_factor,
        "bend_allowance_mm": round(ba, 4),
        "outside_setback_mm": round(ossb, 4),
        "bend_deduction_mm": round(bd, 4),
        "warn": (
            "Inside radius < thickness (check alloy cracking — e.g. Al 6061-T6 needs >= 2-3x T)."
            if args.radius_mm < args.thickness_mm
            else ""
        ),
    }


def cmd_oring(args: argparse.Namespace) -> dict:
    squeeze_pct = (1.0 - args.gland_depth_mm / args.cs_mm) * 100.0
    oring_area = math.pi * (args.cs_mm / 2.0) ** 2
    gland_area = args.gland_depth_mm * args.gland_width_mm
    fill_pct = (oring_area / gland_area) * 100.0
    warnings = []
    if not (15.0 <= squeeze_pct <= 30.0):
        warnings.append(f"Static squeeze {squeeze_pct:.1f}% outside typical 15-30% target.")
    if fill_pct > 85.0:
        warnings.append(f"Groove fill {fill_pct:.1f}% exceeds 85% thermal/swell limit.")
    return {
        "cs_mm": args.cs_mm,
        "gland_depth_mm": args.gland_depth_mm,
        "gland_width_mm": args.gland_width_mm,
        "squeeze_pct": round(squeeze_pct, 2),
        "groove_fill_pct": round(fill_pct, 2),
        "warnings": warnings,
    }


def cmd_thermal(args: argparse.Namespace) -> dict:
    # CTE in um/(m*K) = 1e-6 / K
    dl1 = (args.cte1 * 1e-6) * args.length_mm * args.delta_t_c
    dl2 = (args.cte2 * 1e-6) * args.length_mm * args.delta_t_c
    return {
        "length_mm": args.length_mm,
        "delta_t_c": args.delta_t_c,
        "dl1_mm": round(dl1, 4),
        "dl2_mm": round(dl2, 4),
        "differential_mm": round(dl1 - dl2, 4),
    }


def cmd_beam(args: argparse.Namespace) -> dict:
    # Rectangular section width b, height h (mm), load F (N), length L (mm), E (GPa)
    i_mm4 = args.b_mm * (args.h_mm ** 3) / 12.0
    c_mm = args.h_mm / 2.0
    e_mpa = args.e_gpa * 1000.0
    if args.type == "cantilever":
        m_nmm = args.load_n * args.length_mm
        defl_mm = (args.load_n * args.length_mm ** 3) / (3.0 * e_mpa * i_mm4)
    else:
        m_nmm = args.load_n * args.length_mm / 4.0
        defl_mm = (args.load_n * args.length_mm ** 3) / (48.0 * e_mpa * i_mm4)
    sigma_mpa = m_nmm * c_mm / i_mm4
    return {
        "type": args.type,
        "moment_max_nmm": round(m_nmm, 2),
        "I_mm4": round(i_mm4, 2),
        "bending_stress_mpa": round(sigma_mpa, 2),
        "max_deflection_mm": round(defl_mm, 4),
        "note": "First-principles sanity check only; verify stress concentrations/buckling via FEA.",
    }


def cmd_shaft(args: argparse.Namespace) -> dict:
    # Solid circular shaft: torque T (N*m), diameter d (mm), length L (mm), G (GPa)
    t_nmm = args.torque_nm * 1000.0
    j_mm4 = math.pi * (args.d_mm ** 4) / 32.0
    tau_mpa = t_nmm * (args.d_mm / 2.0) / j_mm4
    g_mpa = args.g_gpa * 1000.0
    theta_deg = math.degrees((t_nmm * args.length_mm) / (g_mpa * j_mm4))
    return {
        "d_mm": args.d_mm,
        "torque_nm": args.torque_nm,
        "J_mm4": round(j_mm4, 2),
        "shear_stress_mpa": round(tau_mpa, 2),
        "twist_deg": round(theta_deg, 4),
        "note": "Pure torsion only; combine with bending/Kt for fatigue checks.",
    }


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Principal Mechanical CAD sanity calculator")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("fit", help="ISO 286-2 hole-basis fit limits (6-80 mm)")
    s.add_argument("diameter", type=float)
    s.add_argument("--hole", default="H7")
    s.add_argument("--shaft", required=True, choices=["g6", "h6", "k6", "p6"])
    s.set_defaults(func=cmd_fit)

    s = sub.add_parser("stackup", help="1D Worst-Case & RSS tolerance stackup")
    s.add_argument("terms", nargs="+", help="Format: nominal:tol (e.g. 50:0.1 -49.5:0.15)")
    s.set_defaults(func=cmd_stackup)

    s = sub.add_parser("fastener-pos", help="GD&T Position at MMC for fastener patterns")
    s.add_argument("--mode", choices=["floating", "fixed"], required=True)
    s.add_argument("--hole-mmc", type=float, required=True)
    s.add_argument("--fastener-mmc", type=float, required=True)
    s.set_defaults(func=cmd_fastener_pos)

    s = sub.add_parser("torque", help="Bolt torque T=K*F*d and engagement guidance")
    s.add_argument("--bolt-d-mm", type=float, required=True)
    s.add_argument("--preload-n", type=float, required=True)
    s.add_argument("--k-factor", type=float, default=0.20)
    s.add_argument("--substrate", choices=list(ENGAGEMENT_FACTORS.keys()), default="steel")
    s.set_defaults(func=cmd_torque)

    s = sub.add_parser("bend", help="Sheet metal BA, OSSB, and bend deduction")
    s.add_argument("--thickness-mm", type=float, required=True)
    s.add_argument("--radius-mm", type=float, required=True)
    s.add_argument("--angle-deg", type=float, default=90.0)
    s.add_argument("--k-factor", type=float, default=0.40)
    s.set_defaults(func=cmd_bend)

    s = sub.add_parser("oring", help="Static radial O-ring squeeze and groove fill")
    s.add_argument("--cs-mm", type=float, required=True)
    s.add_argument("--gland-depth-mm", type=float, required=True)
    s.add_argument("--gland-width-mm", type=float, required=True)
    s.set_defaults(func=cmd_oring)

    s = sub.add_parser("thermal", help="Differential thermal expansion (CTE in um/m*K)")
    s.add_argument("--length-mm", type=float, required=True)
    s.add_argument("--delta-t-c", type=float, required=True)
    s.add_argument("--cte1", type=float, required=True)
    s.add_argument("--cte2", type=float, required=True)
    s.set_defaults(func=cmd_thermal)

    s = sub.add_parser("beam", help="Simple rectangular beam bending sanity check")
    s.add_argument("--type", choices=["cantilever", "simply_supported"], default="cantilever")
    s.add_argument("--load-n", type=float, required=True)
    s.add_argument("--length-mm", type=float, required=True)
    s.add_argument("--b-mm", type=float, required=True)
    s.add_argument("--h-mm", type=float, required=True)
    s.add_argument("--e-gpa", type=float, default=69.0)
    s.set_defaults(func=cmd_beam)

    s = sub.add_parser("shaft", help="Solid circular shaft pure torsion sanity check")
    s.add_argument("--torque-nm", type=float, required=True)
    s.add_argument("--d-mm", type=float, required=True)
    s.add_argument("--length-mm", type=float, required=True)
    s.add_argument("--g-gpa", type=float, default=79.0)
    s.set_defaults(func=cmd_shaft)

    return p


def main() -> int:
    parser = build_parser()
    argv = sys.argv[1:]
    if (
        argv
        and argv[0] == "stackup"
        and "--" not in argv
        and not any(a in ("-h", "--help") for a in argv)
    ):
        argv = [argv[0], "--", *argv[1:]]
    args = parser.parse_args(argv)
    try:
        result = args.func(args)
        print(json.dumps(result, indent=2))
        return 0
    except Exception as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
