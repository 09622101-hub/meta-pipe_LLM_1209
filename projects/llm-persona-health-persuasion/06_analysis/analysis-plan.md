# Stage 06 — Analysis Plan (Fisher-z meta-analysis of prediction accuracy)
## llm-persona-health-persuasion

**Version:** 0.1 draft, 2026-12-20 · **Status:** template/plan only; no data yet
**Linked protocol:** `../01_protocol/pico.yaml`, `outcomes.md` (this file
operationalises it), `../05_extraction/extraction-form.md`, `../05_extraction/rob-form.md`
**Registration:** deferred by user 2026-12-20; OSF recommended. If/when
registered, this plan (locked version) is the analysis section. Any change
after seeing extracted data is a dated deviation (§11), not a silent edit.

---

## 1. Estimand

The average accuracy with which LLM persona/role simulation — and, coded
separately, calibrated LLM prediction — predicts human responses to the same
persuasive messages / experimental manipulations, across domains, with
**health communication as a prespecified subgroup** and simulation type
(persona vs calibrated) as a prespecified moderator. Sheeran et al. 2024-type
calibrated prediction is never silently pooled with persona simulation: the
overall estimate is always reported alongside the simulation-type strata and
the exclude-calibrated sensitivity analysis.

## 2. Primary outcome and Fisher-z transformation

Primary effect per `effect_id`: Pearson correlation *r* between
LLM-predicted/simulated and human-observed values across paired units
(message ratings, condition means, or experimental effects).

- Transform: **z = atanh(r) = ½ · ln[(1+r)/(1−r)]**
- Sampling variance: **Var(z) = 1/(n − 3)**, SE = 1/√(n−3)
- **n = number of paired units correlated** (messages / experiments /
  condition means; extraction field `r_n_paired_units`). It is *not* the
  human participant n and *not* the simulated persona n. Using participant n
  would grossly overstate precision; any effect whose paired-unit n cannot be
  established is excluded from the primary analysis (narrative + author
  contact), never imputed from participant n.
- Pooled z and its CI/PI are **back-transformed with tanh** for reporting as
  r. Report both z-scale model statistics and r-scale interpretation.
- r = ±1.00 exactly (possible with very few paired units): z is infinite.
  Do not winsorise silently. Such effects are flagged, excluded from the
  primary pooled estimate, described narratively, and included only in a
  sensitivity analysis with a stated continuity adjustment (e.g. r capped at
  1 − 1/(2n)) so its influence is visible.
- Negative r values are retained as-is; no folding to |r|.

### Which correlations enter the primary analysis
- **Pearson r:** primary.
- **Spearman ρ:** analysed separately as the rank-correlation secondary
  outcome (Fisher-z with Var ≈ 1.06/(n−3) if pooled). Not converted to
  Pearson in the primary analysis; a sensitivity analysis may apply the
  approximation r ≈ 2·sin(πρ/6) with the assumption stated.
- **Partial / adjusted r:** excluded from primary (different estimand);
  listed narratively.
- **Derived r** (from t, F(1,·), d, or paired means): permitted, flagged
  `r_source = derived_by_reviewer`, formulas in §9; excluded in a sensitivity
  analysis. **Digitised r** likewise flagged and sensitivity-tested.

## 3. Dependency: multiple effects per study

Studies will contribute multiple models, prompts, persona variants, outcomes,
and subgroups sharing one human benchmark. Treating these as independent
would overstate precision.

- **Primary model:** three-level random-effects meta-analysis (effects nested
  within studies; sampling variance at level 1, within-study between-effect
  variance level 2, between-study variance level 3), fitted by REML, with
  **cluster-robust (sandwich) standard errors clustered on `study_id`** as a
  check on model-based SEs. Where the same `benchmark_dataset_id` is reused
  across studies, cluster on benchmark dataset instead and report both.
- **Sensitivity (one effect per study):** prespecified hierarchy, applied
  blind to results: (1) persona simulation over calibrated prediction for the
  persona estimand (calibrated effects form their own stratum); (2) authors'
  headline model/condition; if none, the most recent/largest model; (3)
  message-rating outcome over other outcome types; (4) whole-sample over
  subgroup effects. Rationale per study logged at extraction
  (`primary_effect_flag`).
- Subgroup accuracy effects (by age/sex/race/political identity) are analysed
  only in the subgroup-gap analysis (§6), never pooled with whole-sample
  effects.

## 4. Pooling model, heterogeneity, uncertainty

- Random-effects throughout (true accuracy is expected to vary by domain,
  model, and design; a common-effect model is not defensible here).
- τ² by **REML**; report τ (z-scale) and, descriptively, the implied spread
  on the r scale. Report Cochran's Q and I² with the caveat that I² for
  correlations is heavily driven by paired-unit n and is not comparable to
  I² in intervention meta-analyses.
- **Hartung–Knapp adjustment** for the pooled CI (with the modified
  Knapp–Hartung variance floor so the adjusted SE is never smaller than the
  conventional SE). With very few studies (k < 5) HK intervals are wide for
  good reason; report them anyway and temper conclusions.
- **95% prediction interval** for the true accuracy in a new study:
  ẑ ± t_{k−2} · √(τ² + SE(ẑ)²), back-transformed via tanh. The PI, not only
  the CI, is the headline for "how well would this work in my setting?".
- If k < 3 independent studies overall (or in a stratum): no pooled estimate;
  structured narrative synthesis with per-study r, n, CI. If 3 ≤ k < 5: pool
  with explicit caution, no meta-regression.

## 5. Prespecified subgroups and meta-regression

Moderators (from `outcomes.md` / `pico.yaml`), in priority order:
1. **Simulation type:** persona simulation vs calibrated prediction vs agent.
2. **Domain:** health communication vs other (prespecified subgroup);
   health topic (incl. tobacco) descriptively within health.
3. Persona richness (none/demographics/backstory/interview-grounded/fine-tuned).
4. Calibration seeding (none / few-shot human ratings / fine-tuning).
5. Model family and generation; publication/model year (field moves fast —
   year is a substantive moderator, not a nuisance).
6. Outcome type (rating / choice / intention / behaviour / experimental effect).
7. Human sample (adolescent vs adult; WEIRD vs non-WEIRD).
8. Prompt transparency (verbatim available vs not) and RoB overall judgement.

Rules:
- Subgroup differences are tested by **interaction** (meta-regression
  coefficient / Q-between), never by comparing one subgroup's significance
  against another's non-significance.
- Meta-regression only if **k ≥ 10 studies per covariate**; one covariate at a
  time in primary moderator analyses; multivariable models only if k ≥ 10 per
  included covariate and labelled exploratory. Use HK adjustment; consider
  permutation p-values when k is small.
- Categorical moderators with <3 studies in a level are described, not tested.
- Moderator analyses are hypothesis-testing for items 1–2 (prespecified) and
  exploratory for 3–8; multiplicity is acknowledged, exact p-values reported,
  no selective emphasis on significant moderators.

## 6. Secondary outcomes

| Outcome | Analysis |
|---|---|
| Spearman rank correlation | Fisher-z pooling as §2, separate from Pearson. |
| Direction agreement % | Proportion of paired effects/messages with matching sign/direction. Pool on logit scale (random-effects GLMM / `meta::metaprop` equivalent) with denominator = paired units; report raw counts. |
| Calibration slope & intercept | Narrative + pooled slope (random-effects) only if ≥5 studies report comparable regressions (LLM-predicted regressed on human-observed, stated direction); slope <1 = compression, >1 = exaggeration. |
| Mean bias | Standardised bias (mean LLM−human difference ÷ human SD) pooled if derivable; otherwise narrative. Correlation alone never presented as "accuracy" without bias/calibration context. |
| Effect-size ratio (simulated ÷ human) | Log-ratio pooling where both arm effects are on the same metric and human effect ≠ 0; ratio >1 = overestimation (cf. 2–3× in large-scale replication, competitor scan). Effects with near-zero human denominators flagged, not allowed to dominate. |
| Subgroup accuracy gap | Within-study contrasts of z between human subgroups where reported (paired, so between-study confounding is limited); pooled gap with HK CI. Descriptive if sparse. |

## 7. Sensitivity and influence analyses (prespecified)

1. Exclude calibrated prediction (persona-only estimand).
2. Exclude preprints.
3. Exclude overall High RoB (and, separately, exclude calibration-leakage
   conditions, RoB item 3.4 = No).
4. One-effect-per-study hierarchy (§3) vs three-level primary.
5. Leave-one-**study**-out (not leave-one-effect-out); influence diagnostics
   (studentised residuals, Cook's distance, hat values) via `metafor`.
6. Exclude derived/digitised r; exclude r with paired-unit n < 10.
7. Alternative τ² estimator (Paule–Mandel) and conventional vs HK intervals,
   reported if conclusions differ.
8. Spearman-to-Pearson converted effects added (assumption stated, §2).

## 8. Small-study effects / reporting bias

- Funnel plot of z vs SE only if k ≥ 10, interpreted cautiously: for
  correlations, funnel asymmetry can arise from heterogeneity and from the
  r–n relationship, not only publication bias. Egger-type regression on
  z-scale reported as a test of small-study effects, not proof of bias.
- Compare preprint vs published estimates (also §7.2); compare author-headline
  vs hierarchy-selected effects to probe within-study selective reporting.
- No trim-and-fill as a corrected headline estimate; if shown, labelled
  exploratory. Selection models only if k ≥ 10 and labelled exploratory.
- The bigger bias risk in this field is within-study (best prompt/model
  reported); RoB Domain 5 and extraction `selective_reporting_signal` are the
  primary tools, with §7 analyses as the quantitative check.

## 9. Derivations (record raw inputs + formula for every derived value)

- r from t: r = √(t²/(t²+df)), sign from direction of effect.
- r from F(1,df): t = √F, then as above.
- r from Cohen's d (two-group): r = d/√(d² + 4) under equal-n assumption;
  state assumption, flag derived. (Point-biserial r from d is a different
  estimand from message-level Pearson r — derived values of this kind enter
  only sensitivity analyses unless the pairing is genuinely message-level.)
- r recomputed from paired message-level means (both arms published):
  preferred derivation; recompute Pearson r directly and archive the paired
  values.
- SE/CI for r as reported are cross-checked against 1/√(n−3); discrepancies
  (often a sign that participant n was used) are queried and logged.

## 10. Software and reproducibility

- R with `metafor` (primary: `rma.mv` three-level + `robust()` cluster-robust
  SEs; `rma` for one-effect and secondary analyses) — consistent with the
  reviewer's R workflow. Package versions and `sessionInfo()` archived.
- Analysis dataset = reconciled `05_extraction/effects.csv` + `studies.csv`,
  frozen (hash + date) before analysis; analysis script reads the frozen
  files, never hand-edited copies. Script + frozen data + output log saved
  under `06_analysis/` (`analysis.R`, `output/`).
- Figures: forest plot (r-scale, back-transformed, ordered by domain then
  year, simulation type marked), funnel plot if k ≥ 10, RoB traffic-light
  from `rob-form.md` table, moderator bubble plot for year if meta-regression
  is run.
- Certainty of evidence: GRADE is not directly validated for
  prediction-accuracy meta-analysis; if a certainty summary is presented, it
  is labelled an adapted GRADE-like judgement (risk of bias, inconsistency
  via PI width, indirectness/applicability, imprecision, reporting bias),
  with rationale per domain — not a mechanical GRADE rating.

## 11. Deviations log (start now, append only)

| Date | Change from locked plan | Reason | Decided before/after seeing results? |
|---|---|---|---|
| 2026-12-20 | Plan drafted (v0.1); registration deferred | User decision; OSF recommended | Before data |

## 12. Table/figure shells

- **Table 1:** Included study characteristics (domain, human n + paired-unit
  n, sample type, model/version, simulation type, persona richness,
  calibration, prompt availability).
- **Table 2:** Primary pooled accuracy overall + by simulation type + health
  vs other (k, effects, pooled r [HK CI], PI, τ², I²).
- **Table 3:** Moderator analyses (interaction estimates, exact p, k per level).
- **Table 4:** Sensitivity analyses (§7) side-by-side with primary.
- **Figure 1:** PRISMA flow. **Figure 2:** Forest plot. **Figure 3:** RoB
  traffic-light. **Figure 4:** Funnel plot (if k ≥ 10).

## 13. Sign-off

- [ ] Plan version locked before extraction unblinding / analysis: ____
- [ ] Fisher-z n definition (paired units) confirmed against extraction form
- [ ] Registration decision revisited before formal search (competitor scan
      re-run immediately before registering — fast-moving field)
