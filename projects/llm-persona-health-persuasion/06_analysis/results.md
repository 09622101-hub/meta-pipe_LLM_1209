# Stage 06 Results — Pilot Fisher-z Meta-analysis
## llm-persona-health-persuasion

**Date:** 2026-12-20 · **Status: PILOT — do not cite as a formal pooled estimate.**
Formal search incomplete (Scopus/Embase/PsycINFO/Web of Science/ACM manual
exports missing; preprint search targeted, not exhaustive; backward citation
pending). Screening/extraction were single-agent dual-role *simulations*, not
independent human dual screening/extraction. Registration deferred.
**Code:** `analysis.py` (Python; numpy/scipy) reading
`../05_extraction/effects.csv`. **Outputs:** `forest_data.csv`,
`pooled_summary.csv`, this file. Re-run: `python3 06_analysis/analysis.py`
from the project root.

## 1. Data entering the analysis

Of 13 extracted effect rows from 7 studies, **5 effects from 3 studies** were
Fisher-z-ready (Pearson-type *r* + paired-unit *n*), per `effects.csv`:

| ID | Study / effect | Domain | Method | *r* | *n* paired units | Fisher *z* | SE(*z*) | 95% CI for *r* |
|---|---|---|---|---:|---:|---:|---:|---|
| E01 | Sheeran et al. 2024, Study 1 text messages | health | calibrated | 0.84 | 38 | 1.221 | 0.169 | 0.71–0.91 |
| E02 | Sheeran et al. 2024, Study 2 ads text-only | health | calibrated | 0.53 | 202 | 0.590 | 0.071 | 0.42–0.62 |
| E03 | Sheeran et al. 2024, Study 2 ads text+image | health | calibrated | 0.83 | 202 | 1.188 | 0.071 | 0.78–0.87 |
| E09 | Dillion et al. 2023, moral scenarios | other | calibrated | 0.95 | 464 | 1.832 | 0.047 | 0.94–0.96 |
| E10 | Ashokkumar/Hewitt working paper, experimental effects overall | other | persona | 0.85 | 476 | 1.256 | 0.046 | 0.82–0.87 |

Notes: E02/E03 share one benchmark (dependency). E09/E10 *r* type is coded
Pearson* pending full-text verification; E10 is the working-paper version
(476 effects), not the Nature version (469 effects, *r* not reported in the
abstract checked). Individual CIs above are Fisher-z CIs
(*z* ± 1.96/√(*n*−3), back-transformed) and match the source-reported CIs
for E01–E03 in `effects.csv` to rounding.

Excluded from pooling (8 rows, retained narratively): Bhattacharyya et al.
subgroup *r* = 0.71/0.69 with paired-unit *n* not reported (older groups
*r* = 0.22–0.25, range only); Argyle et al. tetrachoric *r* = 0.90/0.92/0.94
(pure-independent subgroups 0.31/0.41/0.02), *n* not reported;
Ashokkumar/Hewitt unpublished subset *r* = 0.90, *n* not reported, subset of
E10; Peng et al. average *r* = 0.197 across 164 outcomes (Fisher-z variance
1/(*n*−3) invalid for an average correlation); Cho & Lee best-cell *r* = 0.72,
paired-unit *n* not reported, best of 21 cells. A further 10 included studies
had no extractable *r* in the source checked and await full text.

## 2. Methods as implemented (deviations from analysis-plan.md)

- Fisher-z transform *z* = atanh(*r*), Var(*z*) = 1/(*n*−3), *n* = paired
  units (not participants/personas). Random-effects pooling; τ² by REML
  (primary) and DerSimonian–Laird (DL, check). Hartung–Knapp 95% CI with
  the modified Knapp–Hartung SE floor (adjusted SE never below conventional
  SE), per plan §4. 95% prediction interval
  μ̂ ± *t*_{k−2}·√(τ²+SE(μ̂)²), back-transformed with tanh.
- **Deviation (pilot necessity):** the plan's primary model is a three-level
  REML model with cluster-robust SEs (R/metafor). With 5 effects / 3 studies
  that model is not estimable in any informative way, so this pilot fits
  two-level random-effects models in Python and handles dependency by the
  prespecified one-effect-per-study sensitivity instead. The all-effects
  pool therefore *violates independence* (Sheeran ×3, E02/E03 same
  benchmark) and its SE/CI/PI are optimistic. This must be replaced by the
  planned three-level/cluster-robust model (or a one-effect-per-study
  primary) once the formal search and full-text extraction are complete.
- Prespecified rules applied: strata with <3 studies are described, not
  pooled (health = 1 study; calibrated = 2 studies; persona-only = 1
  effect). No meta-regression, subgroup interaction test, or funnel plot
  (k far below thresholds).

## 3. Pooled results

### 3.1 Primary pilot pool — all Fisher-z-ready effects (dependency not modelled)

5 effects, 3 studies (E01, E02, E03, E09, E10):

| Estimator | Pooled *r* | Hartung–Knapp 95% CI | Conventional 95% CI | 95% prediction interval | τ² (z-scale) | τ |
|---|---:|---|---|---|---:|---:|
| REML | **0.84** | 0.58–0.94 | 0.68–0.92 | −0.31–0.99 | 0.194 | 0.44 |
| DL | **0.84** | 0.55–0.95 | 0.66–0.93 | −0.43–0.99 | 0.230 | 0.48 |

Heterogeneity: Q = 231.79, df = 4, p ≈ 5.4×10⁻⁴⁹; I² = 98.3%.
REML weights are near-equal (18–21% per effect) because τ² dominates the
within-effect variances — i.e. the pooled value is close to a simple average
of five very different *z* values, not a precision-weighted consensus.
The prediction interval already spans from negative to near-perfect
correlation, and it is *optimistic* because it treats 5 dependent effects as
the degrees-of-freedom basis rather than 3 studies.

### 3.2 Sensitivity — one effect per study

Sheeran represented by its headline message-rating effect E01
(*r* = 0.84, text messages), with E09 and E10: 3 effects, 3 studies.

| Estimator | Pooled *r* | Hartung–Knapp 95% CI | Conventional 95% CI | 95% PI | τ² | τ |
|---|---:|---|---|---|---:|---:|
| REML | **0.90** | 0.52–0.98 | 0.78–0.95 | −1.00–1.00 | 0.115 | 0.34 |
| DL | **0.90** | 0.42–0.99 | 0.76–0.96 | −1.00–1.00 | 0.152 | 0.39 |

Heterogeneity: Q = 80.79, df = 2, p ≈ 2.9×10⁻¹⁸; I² = 97.5%.
With k = 3 the prediction interval (*t*₁ multiplier) is uninformative
(essentially the full [−1, 1] range) — correctly signalling that these
three studies cannot predict accuracy in a new setting.

Alternative Sheeran selections show how fragile the one-per-study estimate
is to a single coding choice:

| Sheeran effect selected | Pooled *r* (REML) | HK 95% CI | τ² | I² |
|---|---:|---|---:|---:|
| E01 text messages, *r* = 0.84 (headline) | 0.90 | 0.52–0.98 | 0.115 | 97.5% |
| E03 ads text+image, *r* = 0.83 | 0.89 | 0.50–0.98 | 0.123 | 98.0% |
| E02 ads text-only, *r* = 0.53 (lowest) | 0.84 | −0.30–0.99 | 0.382 | 99.1% |

DL results are near-identical for the point estimate in each case
(`pooled_summary.csv`).

### 3.3 Sensitivity — exclude calibrated prediction (persona-only estimand)

Removing Sheeran (E01–E03) and Dillion (E09) leaves **one** persona effect:
Ashokkumar/Hewitt working paper, *r* = 0.85, *n* = 476 paired experimental
effects, 95% CI 0.82–0.87. **No pooling is possible (k = 1).** The pilot
therefore contains no meta-analytic estimate of pure persona-simulation
accuracy at all; the headline pools in §3.1–3.2 are dominated by calibrated
prediction (4 of 5 effects) and must not be quoted as persona accuracy.

### 3.4 Health subgroup — descriptive only (k = 1 study)

All health effects come from Sheeran et al. 2024 (calibrated GPT-4 prediction
of perceived message effectiveness): text messages *r* = 0.84 (*n* = 38,
95% CI 0.71–0.91); advertisements text-only *r* = 0.53 (*n* = 202,
0.42–0.62); advertisements text+image *r* = 0.83 (*n* = 202, 0.78–0.87).
No health pooled estimate is reported (prespecified k < 3 rule). The
within-study modality contrast (0.53 text-only vs 0.83 text+image on the
same ad benchmark) is itself a key finding: accuracy is condition-dependent
even within one study, model, and outcome.

### 3.5 Calibrated stratum — descriptive only (k = 2 studies)

Sheeran (health PME, *r* = 0.53–0.84 across conditions) and Dillion
(moral-scenario ratings, *r* = 0.95, *n* = 464). Range 0.53–0.95; no pooled
estimate or subgroup-difference test (k < 3 per level; interaction testing
would be meaningless at this size).

### 3.6 Influence (leave-one-study-out, from the all-effects set; diagnostic only)

| Omitted study | Remaining effects | Pooled *r* (REML) | HK 95% CI | I² |
|---|---|---:|---|---:|
| Sheeran | E09, E10 | 0.91 | −0.97–1.00 | 98.7% |
| Dillion | E01, E02, E03, E10 | 0.78 | 0.49–0.92 | 95.4% |
| Ashokkumar/Hewitt | E01, E02, E03, E09 | 0.84 | 0.37–0.97 | 98.7% |

Each omission leaves only 2 studies, so these are influence diagnostics,
not estimates. Dillion's *r* = 0.95 is the single most influential effect:
without it the pool falls to 0.78. No omission resolves heterogeneity
(I² ≥ 95% throughout).

## 4. Interpretation — what this pilot can and cannot support

1. **The pooled *r* ≈ 0.84–0.90 is not an answer to the review question.**
   It averages calibrated prediction (Sheeran, Dillion) with one persona
   study, across health PME, moral judgements, and experimental effects,
   with I² ≈ 98% and prediction intervals spanning most of the correlation
   range. It is reported to pilot the pipeline and to make the
   heterogeneity visible, not for citation.
2. **Selection into "Fisher-z-ready" is itself biased upward.** The effects
   that could not be pooled include the lowest accuracy signals in the
   extraction set: Peng et al.'s average *r* = 0.197 across 164 outcomes,
   Argyle pure-independent subgroups down to *r* = 0.02, Bhattacharyya
   older-age subgroups *r* = 0.22–0.25, and Cho & Lee's best cell
   *r* = 0.72 (below its own 0.80 threshold). A formal analysis that only
   pools conveniently reported Pearson *r* with paired-unit *n* would
   overstate accuracy; per-outcome data (Peng), subgroup effects, and
   full-text retrieval for the 10 included studies without extractable *r*
   are essential, not optional.
3. **Correlation is not calibration.** None of the five pooled effects, as
   extracted, carries a calibration slope/intercept or mean-bias estimate;
   the Ashokkumar/Hewitt source is flagged in the RoB table for systematic
   effect-size overestimation despite *r* = 0.85. Ranking messages well
   (high *r*) is compatible with systematically exaggerating effect sizes.
4. **Health evidence = one calibrated study.** There is currently no
   pooled health estimate and no persona-simulation health PME estimate in
   the extractable set. Any heated-tobacco message-pretesting application
   would be extrapolating from Sheeran-type calibrated prediction, with
   modality (text-only *r* = 0.53) as a demonstrated failure mode.
5. **RoB context:** the three pooled studies were each judged "Some
   concerns" overall in the pilot RoB table (mostly Unclear-driven, without
   full text). The three "High" RoB extracted studies (Bhattacharyya,
   Argyle, Cho & Lee) contributed no pooled effects — another reason the
   pilot pool looks cleaner than the underlying evidence base.

## 5. What must happen before formal analysis

1. Complete manual database exports (Scopus, Embase, PsycINFO, WoS, ACM),
   exhaustive preprint search, backward citation; reconcile the PubMed
   count inconsistency (151 deduped vs 629 unique PMIDs) before any PRISMA
   counts are reported as final.
2. Independent human dual screening (calibrate the E4 survey-mimicry
   borderline), full-text retrieval for all included + awaiting studies,
   human dual extraction with locators, RoB with support quotes.
3. Verify *r* type for Dillion/Ashokkumar, paired-unit *n* for
   Bhattacharyya/Argyle/Cho & Lee, per-outcome *r* for Peng, Nature-version
   *r* for Ashokkumar; extract calibration/bias and subgroup-gap outcomes.
4. Lock and register the protocol/analysis plan (OSF recommended;
   registration currently deferred) before formal screening; then fit the
   planned three-level REML model with cluster-robust SEs, prespecified
   moderators only if k permits, and the full sensitivity set in
   `analysis-plan.md` §7.
