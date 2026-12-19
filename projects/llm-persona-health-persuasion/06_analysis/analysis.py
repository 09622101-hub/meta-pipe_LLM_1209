#!/usr/bin/env python3
"""
Stage 06 pilot Fisher-z meta-analysis: llm-persona-health-persuasion.

Reads ../05_extraction/effects.csv, pools only fisher_z_ready == "yes"
effects (Pearson-type r with paired-unit n), and writes:
  - forest_data.csv   (per-effect z, SE, 95% CI on r scale, RE weights)
  - pooled_summary.csv (one row per analysis x tau2 estimator)

Estimators: DerSimonian-Laird (DL) and REML tau^2, random-effects pooling
on Fisher-z scale, back-transformed with tanh. Hartung-Knapp CI uses the
modified Knapp-Hartung floor (adjusted SE never below conventional SE),
per analysis-plan.md section 4. 95% prediction interval:
mu +/- t_{k-2} * sqrt(tau2 + SE(mu)^2), back-transformed.

PILOT CAVEATS (see results.md): formal search incomplete; screening /
extraction were single-agent dual-role simulations; only 5 effects /
3 studies are Fisher-z-ready; Sheeran contributes 3 dependent effects
(E02/E03 share one benchmark). The all-effects pool therefore violates
independence and is reported only alongside the one-effect-per-study
sensitivity. Health subgroup = 1 study -> descriptive only.
Exclude-calibrated = 1 effect -> no pooling.
"""
import csv
import math
import os

import numpy as np
from scipy import optimize, stats

HERE = os.path.dirname(os.path.abspath(__file__))
EFFECTS = os.path.join(HERE, "..", "05_extraction", "effects.csv")


def load_effects():
    with open(EFFECTS, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    ready = []
    for r in rows:
        if r["fisher_z_ready"].strip().lower() != "yes":
            continue
        r_val = float(r["r"])
        n = int(r["n_paired_units"])
        z = math.atanh(r_val)
        v = 1.0 / (n - 3)
        ready.append(
            {
                "effect_id": r["effect_id"],
                "study": r["study"],
                "study_key": r["study"].split(" Study")[0].split(" ads")[0]
                .split(" experimental")[0].split(" moral")[0].strip(),
                "domain": r["domain"],
                "method": r["method"],
                "r": r_val,
                "n": n,
                "z": z,
                "v": v,
                "se": math.sqrt(v),
                "metric_type": r["metric_type"],
            }
        )
    return rows, ready


def tau2_dl(z, v):
    k = len(z)
    w = 1.0 / v
    mu_fe = np.sum(w * z) / np.sum(w)
    q = float(np.sum(w * (z - mu_fe) ** 2))
    c = np.sum(w) - np.sum(w**2) / np.sum(w)
    tau2 = max(0.0, (q - (k - 1)) / c) if c > 0 else 0.0
    return tau2, q


def tau2_reml(z, v):
    """REML tau^2 by maximising the restricted log-likelihood (1-D)."""

    def neg_reml(t2):
        w = 1.0 / (v + t2)
        mu = np.sum(w * z) / np.sum(w)
        return 0.5 * (
            np.sum(np.log(v + t2))
            + math.log(np.sum(w))
            + np.sum(w * (z - mu) ** 2)
        )

    res = optimize.minimize_scalar(
        neg_reml, bounds=(0.0, 10.0), method="bounded",
        options={"xatol": 1e-10},
    )
    # Boundary check: REML optimum can sit at tau2 = 0.
    if neg_reml(0.0) <= res.fun:
        return 0.0
    return float(res.x)


def pool(effects, estimator="REML"):
    """Random-effects pool of Fisher-z effects. Returns dict or None if k<2."""
    k = len(effects)
    if k < 2:
        return None
    z = np.array([e["z"] for e in effects], dtype=float)
    v = np.array([e["v"] for e in effects], dtype=float)
    tau2_dl_val, q = tau2_dl(z, v)
    tau2 = tau2_dl_val if estimator == "DL" else tau2_reml(z, v)
    w = 1.0 / (v + tau2)
    mu = float(np.sum(w * z) / np.sum(w))
    se_conv = float(math.sqrt(1.0 / np.sum(w)))
    df = k - 1
    # Hartung-Knapp (modified: SE floor at conventional SE)
    q_hk = float(np.sum(w * (z - mu) ** 2) / df) if df > 0 else float("nan")
    se_hk_raw = math.sqrt(q_hk / np.sum(w)) if df > 0 else float("nan")
    se_hk = max(se_hk_raw, se_conv)
    t_crit = float(stats.t.ppf(0.975, df)) if df > 0 else float("nan")
    ci_hk = (mu - t_crit * se_hk, mu + t_crit * se_hk)
    ci_conv = (mu - 1.959964 * se_conv, mu + 1.959964 * se_conv)
    # Prediction interval (needs k >= 3 for t_{k-2})
    if k >= 3:
        t_pi = float(stats.t.ppf(0.975, k - 2))
        half = t_pi * math.sqrt(tau2 + se_conv**2)
        pi = (mu - half, mu + half)
    else:
        pi = (float("nan"), float("nan"))
    i2 = max(0.0, (q - df) / q) * 100 if q > 0 else 0.0
    return {
        "k_effects": k,
        "k_studies": len({e["study_key"] for e in effects}),
        "estimator": estimator,
        "mu_z": mu,
        "se_conv": se_conv,
        "se_hk_raw": se_hk_raw,
        "se_hk_modified": se_hk,
        "q_hk": q_hk,
        "pooled_r": math.tanh(mu),
        "ci_hk_r": (math.tanh(ci_hk[0]), math.tanh(ci_hk[1])),
        "ci_hk_z": ci_hk,
        "ci_conv_r": (math.tanh(ci_conv[0]), math.tanh(ci_conv[1])),
        "pi_r": (math.tanh(pi[0]), math.tanh(pi[1])),
        "pi_z": pi,
        "tau2": float(tau2),
        "tau": float(math.sqrt(tau2)),
        "Q": q,
        "Q_df": df,
        "Q_p": float(stats.chi2.sf(q, df)) if df > 0 else float("nan"),
        "I2_pct": i2,
        "weights_pct": [float(100 * wi / np.sum(w)) for wi in w],
    }


def fmt_pool(label, effects, res):
    ids = ",".join(e["effect_id"] for e in effects)
    return (
        f"{label} [{ids}] {res['estimator']}: k_eff={res['k_effects']} "
        f"k_studies={res['k_studies']} pooled r={res['pooled_r']:.3f} "
        f"HK 95% CI [{res['ci_hk_r'][0]:.3f}, {res['ci_hk_r'][1]:.3f}] "
        f"conv CI [{res['ci_conv_r'][0]:.3f}, {res['ci_conv_r'][1]:.3f}] "
        f"PI [{res['pi_r'][0]:.3f}, {res['pi_r'][1]:.3f}] "
        f"mu_z={res['mu_z']:.3f} tau2={res['tau2']:.4f} tau={res['tau']:.3f} "
        f"Q={res['Q']:.2f} (df={res['Q_df']}, p={res['Q_p']:.4g}) "
        f"I2={res['I2_pct']:.1f}%"
    )


def main():
    all_rows, ready = load_effects()
    by_id = {e["effect_id"]: e for e in ready}
    print(f"effects.csv rows={len(all_rows)}  Fisher-z-ready={len(ready)} "
          f"studies={len({e['study_key'] for e in ready})}")
    for e in ready:
        lo = math.tanh(e["z"] - 1.959964 * e["se"])
        hi = math.tanh(e["z"] + 1.959964 * e["se"])
        print(f"  {e['effect_id']} {e['study']}: r={e['r']:.3f} n={e['n']} "
              f"z={e['z']:.4f} SE={e['se']:.4f} 95% CI r [{lo:.3f}, {hi:.3f}] "
              f"domain={e['domain']} method={e['method']}")

    analyses = [
        # (key, label, effects, note)
        ("primary_all_effects",
         "PRIMARY (pilot, all Fisher-z-ready effects; Sheeran dependency NOT modelled)",
         ready,
         "5 effects / 3 studies; E02+E03 share one benchmark"),
        ("one_per_study_headline",
         "SENSITIVITY one effect per study (Sheeran headline E01 text messages)",
         [by_id[i] for i in ("E01", "E09", "E10")],
         "Hierarchy: authors' headline message-rating effect for Sheeran"),
        ("one_per_study_alt_text_image",
         "SENSITIVITY one per study, Sheeran = E03 (ads text+image)",
         [by_id[i] for i in ("E03", "E09", "E10")],
         "Alternative Sheeran selection"),
        ("one_per_study_alt_text_only",
         "SENSITIVITY one per study, Sheeran = E02 (ads text-only, lowest)",
         [by_id[i] for i in ("E02", "E09", "E10")],
         "Alternative Sheeran selection; shows selection fragility"),
        ("loso_leave_sheeran",
         "INFLUENCE leave-Sheeran-out (from all-effects set)",
         [by_id[i] for i in ("E09", "E10")],
         "k_studies=2: diagnostic only, not a formal pooled estimate"),
        ("loso_leave_dillion",
         "INFLUENCE leave-Dillion-out (from all-effects set)",
         [by_id[i] for i in ("E01", "E02", "E03", "E10")],
         "Diagnostic only"),
        ("loso_leave_ashokkumar",
         "INFLUENCE leave-Ashokkumar/Hewitt-out (from all-effects set)",
         [by_id[i] for i in ("E01", "E02", "E03", "E09")],
         "Diagnostic only; all remaining effects calibrated"),
    ]

    summary_rows = []
    results = {}
    for key, label, effects, note in analyses:
        for est in ("REML", "DL"):
            res = pool(effects, est)
            results[(key, est)] = res
            print(fmt_pool(label, effects, res))
            summary_rows.append({
                "analysis": key, "label": label,
                "effect_ids": ";".join(e["effect_id"] for e in effects),
                "k_effects": res["k_effects"], "k_studies": res["k_studies"],
                "estimator": est,
                "pooled_r": round(res["pooled_r"], 4),
                "ci_hk_lo_r": round(res["ci_hk_r"][0], 4),
                "ci_hk_hi_r": round(res["ci_hk_r"][1], 4),
                "ci_conv_lo_r": round(res["ci_conv_r"][0], 4),
                "ci_conv_hi_r": round(res["ci_conv_r"][1], 4),
                "pi_lo_r": round(res["pi_r"][0], 4) if res["k_effects"] >= 3 else "",
                "pi_hi_r": round(res["pi_r"][1], 4) if res["k_effects"] >= 3 else "",
                "mu_z": round(res["mu_z"], 4),
                "se_conv": round(res["se_conv"], 4),
                "se_hk_modified": round(res["se_hk_modified"], 4),
                "tau2": round(res["tau2"], 4), "tau": round(res["tau"], 4),
                "Q": round(res["Q"], 3), "Q_df": res["Q_df"],
                "Q_p": f"{res['Q_p']:.4g}", "I2_pct": round(res["I2_pct"], 1),
                "note": note,
            })

    # Non-pooled strata (prespecified rules: k_studies < 3 -> descriptive)
    persona_only = [e for e in ready if e["method"] == "persona"]
    health = [e for e in ready if e["domain"] == "health"]
    calibrated = [e for e in ready if e["method"] == "calibrated"]
    print("\nNON-POOLED STRATA")
    print(f"  Exclude-calibrated / persona-only: {len(persona_only)} effect(s) "
          f"{[e['effect_id'] for e in persona_only]} -> no pooling (k=1)")
    for e in persona_only:
        lo = math.tanh(e["z"] - 1.959964 * e["se"])
        hi = math.tanh(e["z"] + 1.959964 * e["se"])
        print(f"    {e['effect_id']} r={e['r']:.3f} n={e['n']} 95% CI [{lo:.3f}, {hi:.3f}]")
    print(f"  Health subgroup: {len(health)} effects, "
          f"{len({e['study_key'] for e in health})} study -> descriptive only")
    for e in health:
        lo = math.tanh(e["z"] - 1.959964 * e["se"])
        hi = math.tanh(e["z"] + 1.959964 * e["se"])
        print(f"    {e['effect_id']} r={e['r']:.3f} n={e['n']} 95% CI [{lo:.3f}, {hi:.3f}]")
    print(f"  Calibrated stratum: {len(calibrated)} effects, "
          f"{len({e['study_key'] for e in calibrated})} studies -> descriptive only "
          f"(r range {min(e['r'] for e in calibrated):.2f}-{max(e['r'] for e in calibrated):.2f})")

    # Forest data: per-effect rows + RE weights under primary & one-per-study REML
    prim_w = dict(zip([e["effect_id"] for e in ready],
                      results[("primary_all_effects", "REML")]["weights_pct"]))
    ops_ids = ["E01", "E09", "E10"]
    ops_w = dict(zip(ops_ids,
                     results[("one_per_study_headline", "REML")]["weights_pct"]))
    forest_path = os.path.join(HERE, "forest_data.csv")
    with open(forest_path, "w", newline="", encoding="utf-8") as f:
        wtr = csv.writer(f)
        wtr.writerow(["effect_id", "study", "domain", "method", "metric_type",
                      "r", "n_paired_units", "fisher_z", "se_z",
                      "ci95_lo_r", "ci95_hi_r",
                      "weight_pct_primary_reml_all5",
                      "weight_pct_one_per_study_reml"])
        for e in ready:
            lo = math.tanh(e["z"] - 1.959964 * e["se"])
            hi = math.tanh(e["z"] + 1.959964 * e["se"])
            wtr.writerow([e["effect_id"], e["study"], e["domain"], e["method"],
                          e["metric_type"], e["r"], e["n"],
                          round(e["z"], 4), round(e["se"], 4),
                          round(lo, 4), round(hi, 4),
                          round(prim_w[e["effect_id"]], 2),
                          round(ops_w[e["effect_id"]], 2) if e["effect_id"] in ops_w else ""])
    print(f"\nwrote {forest_path}")

    summary_path = os.path.join(HERE, "pooled_summary.csv")
    with open(summary_path, "w", newline="", encoding="utf-8") as f:
        wtr = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
        wtr.writeheader()
        wtr.writerows(summary_rows)
    print(f"wrote {summary_path}")


if __name__ == "__main__":
    main()
