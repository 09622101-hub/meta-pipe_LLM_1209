# Stage 05 — Data Extraction Form (dual extractor)
## llm-persona-health-persuasion

**Version:** 0.1 draft, 2026-12-20 · **Status:** template only; no extraction done yet
**Linked protocol:** `../01_protocol/pico.yaml`, `eligibility.md`, `outcomes.md`;
screening: `../03_screening/screening-form.md`; RoB: `rob-form.md`;
analysis: `../06_analysis/analysis-plan.md`
**Registration:** deferred 2026-12-20. Lock this form (version + date) before
formal extraction; log later changes as deviations.

---

## 1. Unit structure — read first

Extraction is hierarchical. Confusing these levels is the main error risk in
this review, especially for the correlation denominator (see analysis plan).

```
study_id            one independent human-benchmark dataset / investigation
 └─ report_id       journal article, preprint, thesis… (a study may have several)
     └─ experiment_id   one message set or experimental manipulation set
         └─ condition_id  one LLM configuration: model × persona × prompt × calibration
             └─ effect_id   one accuracy estimate (one r / agreement / effect-size pair)
```

- **One row per `effect_id`** in the effects table; study-level fields live in
  a separate study table and are joined by `study_id`. Never flatten by
  copying a study-level r onto multiple rows.
- The **n for Fisher-z is the number of paired units correlated** (messages,
  experiments, or condition means) — *not* the number of human participants
  and *not* the number of simulated personas. All three n's are extracted
  separately (§4–§6) so the analysis can never pick the wrong one silently.
- If the same human benchmark dataset is reused across papers (e.g. a common
  experiment bank), assign a shared `benchmark_dataset_id` so dependency can
  be modelled / deduplicated in analysis.

## 2. Dual-extraction procedure

1. **Two extractors extract independently** into separate copies (A and B),
   blinded to each other, including verbatim source locators (§8).
2. **Pilot:** both extract the same 3–5 included studies spanning simulation
   types (at least one persona simulation, one calibrated prediction of the
   Sheeran type, one experimental-effect replication if available). Compare
   field-by-field, fix definitions, bump version, re-extract pilot studies
   under the locked form.
3. **Reconciliation:** a field-by-field diff (scripted where possible) lists
   every discrepancy. Extractors resolve by returning to the source together;
   unresolved items go to a third adjudicator. The reconciled value, both
   original values, and the resolution rationale are kept in a discrepancy log
   — originals are never overwritten silently.
4. **Numeric fields** (r, n, means, SDs, effect sizes) require exact agreement
   or adjudication; **categorical fields** report percent agreement / κ on the
   pilot and a 10% audit sample thereafter.
5. If one extractor is a machine/LLM assistant: the human extractor remains
   extractor of record for every numeric value; machine output is treated as
   extractor B and verified value-by-value against the source locator before
   reconciliation. Model, version, date, and extraction prompt are archived.
   (This mirrors the person/machine screening safeguard; AI is an assisting
   first extractor, human review is required.)
6. Missing/unclear data: code `NR` (not reported), `UNCLEAR`, or `NA`
   (not applicable) — never leave blank, never guess. Author contact: 2
   attempts ≥2 weeks apart, logged with dates; data received are flagged
   `source = author_correspondence`.

## 3. Study / report identification

| Variable | Definition / allowed values |
|---|---|
| `study_id`, `report_id`, `benchmark_dataset_id` | See §1. `benchmark_dataset_id` shared when human data are reused across studies. |
| `authors`, `year`, `title`, `journal_or_server`, `doi`, `pmid_or_arxiv` | Verbatim. Preprint flag + later journal version linked, not double-counted. |
| `publication_type` | journal_article / preprint / conference / thesis / report |
| `country_of_human_sample`, `funding`, `coi_declared` | As reported; `NR` if absent. |
| `preregistered` | yes (registry + ID) / no / NR. Applies to the primary study, not this review. |
| `domain` | health_communication / politics / marketing_consumer / psychology_social / economics / other (specify). Health = prespecified subgroup; code by message/experiment content, not journal. |
| `health_topic` | If health: tobacco / vaccination / diet / alcohol / other (specify). Tobacco coded explicitly given lab relevance — but eligibility is not restricted to it. |

## 4. Human benchmark (reference standard)

| Variable | Definition / allowed values |
|---|---|
| `human_n_participants` | Total human participants contributing benchmark responses. |
| `human_sample_type` | adolescent / adult / mixed; student / general_population / patient / other |
| `human_age_mean_sd`, `human_sex_gender_dist`, `human_race_ethnicity_dist` | As reported; needed for subgroup accuracy-gap outcome. |
| `weird_flag` | WEIRD / non-WEIRD / mixed / unclear, with basis (country + sample). |
| `human_recruitment`, `human_data_source` | newly_collected / published_prior_study / public_dataset (name it) |
| `human_timing` | When human data were collected relative to model release (before/after; dates if given) — contamination relevance. |
| `n_messages_or_experiments` | **Number of paired units** (messages / vignettes / experiments / condition means). This is the Fisher-z n. Record what the unit is in `paired_unit_type`. |
| `paired_unit_type` | message / experiment / condition_mean / item / other |
| `human_outcome_measure` | e.g. PME scale (items, range, reliability α), attitude, intention, choice, behaviour; scale direction (higher = more persuasive?). |
| `human_effect` | Human-arm effect size + type (d / g / r / OR / mean difference) + CI/SE if reported. |

## 5. LLM index test (per `condition_id`)

| Variable | Definition / allowed values |
|---|---|
| `simulation_type` | **persona_simulation** / **calibrated_prediction** / agent_simulation / hybrid. Sheeran-type seeding = calibrated_prediction even if authors call it simulation. |
| `model_name_exact`, `model_version_snapshot`, `model_access_date`, `access_route` | Verbatim (e.g. API vs web UI, snapshot/date string). `NR` is a finding, not a blank. |
| `model_family`, `model_generation` | Coded for moderator analysis (e.g. GPT / Claude / Llama / other; generation as reported). |
| `open_or_closed_weights` | open / closed / NR |
| `temperature`, `top_p`, `max_tokens`, `seed`, `system_prompt` | As reported; `NR` per parameter. |
| `prompt_verbatim_available` | full_text / supplement / repository (URL/DOI) / paraphrase_only / NR |
| `persona_richness` | none_generic / demographics_only / demographics_plus_backstory / interview_or_survey_grounded / fine_tuned_on_human_data |
| `persona_source` | How personas were constructed (census, survey respondents, invented, prior participants' data…). |
| `n_personas`, `n_runs_per_persona`, `aggregation` | Simulated sample size; repetitions; how repeated runs were combined (mean / median / first run / pooled). |
| `calibration_seeding` | none / few_shot_human_ratings (how many, from which messages) / fine_tuning / other. **Train/test separation:** were seeded messages excluded from the evaluated set? yes / no / unclear. |
| `exclusions_refusals_parse_failures` | n and handling; were failed/refused responses dropped, retried, imputed? |
| `llm_effect` | Simulated-arm effect size + type + CI/SE, same metric as `human_effect` where possible. |

## 6. Accuracy outcomes (per `effect_id`)

| Variable | Definition / allowed values |
|---|---|
| `outcome_type` | message_rating / choice / behaviour_intention / behaviour / experimental_effect / other |
| `r_value`, `r_type` | Pearson / Spearman / Kendall / partial (partial excluded from primary analysis) / other. Sign as reported; note if scale direction was reversed in either arm. |
| `r_n_paired_units` | n actually used in the correlation. Must equal or be reconciled with `n_messages_or_experiments`; flag any discrepancy. |
| `r_ci_or_p` | As reported. |
| `r_source` | reported / derived_by_reviewer (formula in analysis plan) / digitised_from_figure / author_correspondence |
| `rank_agreement`, `direction_agreement_pct` (+ denominator) | Secondary outcomes; denominator = number of paired effects/messages judged. |
| `calibration_slope`, `calibration_intercept`, `mean_bias` (+ SD) | LLM-predicted vs human-observed regression/bias, with units and which variable was regressed on which. |
| `effect_size_ratio` | simulated ÷ human effect, if reported; otherwise derived in analysis from §4/§5 effects (flag derived). |
| `subgroup_accuracy` | Accuracy by human subgroup (age/sex/race/political identity) — one effect row per subgroup, `subgroup` field filled; never pooled with whole-sample rows. |
| `primary_effect_flag` | Reviewer-designated primary effect per study per analysis-plan hierarchy, with rationale. Authors' "headline" effect coded separately as `author_headline_flag` — the two may differ. |
| `selective_reporting_signal` | Were multiple models/prompts/outcomes run but only some reported? yes / no / unclear + evidence. Feeds RoB. |

**Derived/digitised values:** record the raw inputs (paired means, t, F, d,
figure) alongside the derived r, the formula/tool used, and extractor
initials. Digitisation (e.g. WebPlotDigitizer) is done independently by both
extractors; if the two digitised r's differ by >0.02, adjudicate before use.

## 7. Worked coding illustration (not extracted data)

Sheeran et al., *JAMA Pediatrics* 2024, as described in the protocol:
`simulation_type = calibrated_prediction`; `calibration_seeding =
few_shot_human_ratings`; `domain = health_communication`;
`outcome_type = message_rating` (PME); headline r = 0.84 for text messages.
Everything else — `r_n_paired_units`, train/test separation, model snapshot,
temperature, prompt availability — must be verified from the full text and
supplement at extraction. This row illustrates coding decisions only; it is
not a substitute for dual extraction.

## 8. Source locators and audit trail (every row)

```csv
effect_id,study_id,report_id,experiment_id,condition_id,
extractor,extraction_date,form_version,
source_locator,verbatim_quote_or_value,page_table_figure,
r_source,notes_uncertainty
```

- `source_locator` is mandatory for every numeric value: page + table/figure/
  supplement section, precise enough for the other extractor to find it in
  under a minute.
- Uncertainty is recorded, not resolved by guessing: `notes_uncertainty`
  carries the question into reconciliation/adjudication.

## 9. File structure

| File (proposed) | Contents |
|---|---|
| `05_extraction/studies.csv` | One row per `study_id` (§3–§4 study-level fields) |
| `05_extraction/effects.csv` | One row per `effect_id` (§5–§6 + locators) — analysis-ready after reconciliation |
| `05_extraction/extraction-A.csv`, `extraction-B.csv` | Independent extractor copies, retained unedited |
| `05_extraction/discrepancy-log.md` | Field, A value, B value, reconciled value, rationale, adjudicator if any |
| `05_extraction/author-contact-log.md` | Who, when, what asked, response |

## 10. Sign-off

- [ ] Pilot extraction (3–5 studies, mixed simulation types) done; agreement reported
- [ ] Form version locked: ____ · Date: ____
- [ ] `r_n_paired_units` definition briefed to both extractors (paired units, not participants/personas)
- [ ] Discrepancy log and author-contact log started
