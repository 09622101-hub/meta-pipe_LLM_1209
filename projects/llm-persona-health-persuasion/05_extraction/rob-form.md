# Stage 05 — Risk of Bias / Quality Form (QUADAS-like, adapted for LLM validation studies)
## llm-persona-health-persuasion

**Version:** 0.1 draft, 2026-12-20 · **Status:** template only; no assessments done yet
**Linked:** `extraction-form.md` (same folder), `../01_protocol/outcomes.md`,
`../06_analysis/analysis-plan.md` (RoB sensitivity analyses)

> **What this tool is and is not.** This is an *adaptation* of the QUADAS-2
> logic (index test vs reference standard; signalling questions → domain
> judgements; applicability judged separately from bias) to LLM
> persona-simulation / calibrated-prediction validation studies, where the
> **LLM simulation is the index test** and the **human benchmark is the
> reference standard**. It is **not a validated instrument** and must be
> described as an adapted, study-specific tool in any manuscript — never as
> "QUADAS-2" unqualified. RoB 2 / ROBINS-I do not fit this design (no
> randomised intervention effect is being estimated) and are not used.
> No numeric quality score is computed: domain judgements are reported as a
> profile, per QUADAS-2 guidance against summary scores.

---

## 1. Assessment procedure

- **Two assessors independently**, blinded to each other, after (or alongside)
  extraction; every signalling answer needs a **support quote + locator**
  (page/table/supplement), copied from the extraction locators where possible.
- **Pilot** on the same 3–5 studies as extraction pilot; compare domain
  judgements, clarify signalling-question wording, lock version.
- Disagreements resolved by discussion, then third adjudicator. Original
  judgements retained in the log.
- Assess at the **study level**, but if conditions within a study differ
  materially (e.g. one model version reported, another not; calibration
  leakage in one arm only), assess per `condition_id` and carry the
  condition-level judgement into analysis. Record which level was used.
- `Unclear` means *not reported / cannot tell* — it is not a middle grade of
  bias. A domain dominated by `Unclear` on critical items is judged
  **Some concerns** at best, and the reporting gap itself is reported as a
  finding (prompt/model transparency is a prespecified moderator).
- If an assessor is a machine/LLM assistant, it is assessor B only; a human
  verifies every signalling answer against its locator. Model/version/prompt
  archived. (AI as assisting first appraiser; human review required.)

**Judgement scale per domain:** Low risk / Some concerns / High risk.
**Applicability per domain (where marked):** Low concern / High concern / Unclear.

## 2. Domain 1 — Human benchmark (reference standard)

*Could the human data misrepresent the responses the LLM is claimed to predict?*

| # | Signalling question | Yes / No / Unclear |
|---|---|---|
| 1.1 | Were human responses collected on the **same messages/manipulations** the LLM simulated, with identical wording/scales? | |
| 1.2 | Is the human sample described (n, age, recruitment, population) and plausibly the population the simulation claims to represent? | |
| 1.3 | Is the human outcome measure validated/reliable (e.g. PME scale items + reliability reported), or a single ad-hoc item? | |
| 1.4 | Were human data collected **independently** of the LLM outputs (raters not shown LLM predictions; benchmark not selected because it agreed)? | |
| 1.5 | Is the number of paired units (messages/experiments) adequate and reported, so the correlation is not based on a handful of points? | |
| 1.6 | **Contamination check:** could the human benchmark (published dataset/experiments) plausibly be in the model's training data, inflating agreement? (Consider benchmark publication date vs model cutoff; authors' discussion.) | |
| 1.7 | If a published/historical benchmark was reused, is it identified precisely enough to check overlap with other included studies? | |

*High-risk examples:* different stimuli in human vs LLM arms; benchmark
cherry-picked post hoc; well-known published effects a model could memorise,
with no contamination discussion or held-out/novel stimuli.
**Applicability:** does the human population match the review's target
inference (e.g. adolescents for a youth health-message claim)?

## 3. Domain 2 — LLM index test: model & version transparency

*Could the simulation be reproduced, and is it the model claimed?*

| # | Signalling question | Yes / No / Unclear |
|---|---|---|
| 2.1 | Exact model named (not just "GPT" / "an LLM")? | |
| 2.2 | Version/snapshot and access date reported (guards against silent model updates)? | |
| 2.3 | Access route reported (API vs consumer UI) and decoding parameters (temperature, top-p, seed) reported or stated as defaults? | |
| 2.4 | Was the same model/configuration used for all reported conditions, or are mid-study switches disclosed? | |
| 2.5 | For fine-tuned models: training data described, and disjoint from the evaluated human benchmark? | |

*High-risk examples:* unnamed model; "ChatGPT" with no date/version in a
period spanning known updates; fine-tuning on the evaluation data.
**Applicability:** is the model generation still relevant to current use, or
superseded? (Applicability, not bias — old models are coded, not excluded.)

## 4. Domain 3 — Prompt & persona construction

*Could prompting choices have manufactured the agreement?*

| # | Signalling question | Yes / No / Unclear |
|---|---|---|
| 3.1 | Full prompt(s) available verbatim (text/supplement/repository), including system prompt? | |
| 3.2 | Persona construction described (source of demographics/backstories/interviews) and matched to the human sample it claims to simulate? | |
| 3.3 | Was the prompt/persona design fixed before seeing human benchmark results (preregistered or stated), rather than iterated until agreement improved? | |
| 3.4 | **Calibration leakage:** if seeded/few-shot with human ratings, were seeded messages **excluded** from the evaluated set (proper train/test separation)? | |
| 3.5 | Did the prompt avoid leaking the expected answer (e.g. telling the model the hypothesis, condition labels that reveal the intended effect, or human ratings of the test items)? | |
| 3.6 | Were multiple prompts/persona variants tried, and are all (not only the best-performing) reported? | |

*High-risk examples:* prompt tuned on the test benchmark; calibration seed
overlapping evaluated messages; only the best of many prompts reported with
no disclosure. Item 3.4 = No is **automatically High risk** for that condition.

## 5. Domain 4 — Sampling of simulated respondents & runs

*Is the simulated sample a fair, stable counterpart to the human sample?*

| # | Signalling question | Yes / No / Unclear |
|---|---|---|
| 4.1 | Number of personas/simulated respondents reported and justified or matched to the human sample composition? | |
| 4.2 | Persona sampling method described (random draw from a defined population vs hand-picked exemplars)? | |
| 4.3 | Stochastic variability handled: multiple runs, or temperature/seed fixed and stated, with run-to-run variability reported? | |
| 4.4 | Aggregation across personas/runs prespecified and appropriate (not e.g. selecting the run closest to human data)? | |
| 4.5 | Refusals, parse failures, and excluded simulated responses counted and handled transparently (not silently dropped if non-random)? | |
| 4.6 | Independence respected in analysis: repeated runs of one persona not treated as independent respondents to inflate n? | |

*High-risk examples:* single run at default temperature presented as "the"
simulated sample with no variability; best run selected; large silent
exclusion of refusals on sensitive (e.g. tobacco) content.

## 6. Domain 5 — Outcome measurement & analysis / selective reporting

*Could the accuracy estimate itself be biased upward?*

| # | Signalling question | Yes / No / Unclear |
|---|---|---|
| 5.1 | Accuracy metric(s) prespecified or all computed metrics reported (not only the largest r among Pearson/Spearman/agreement)? | |
| 5.2 | Correlation computed over the correct paired units with n reported (messages/experiments — not participants or personas)? | |
| 5.3 | Range of stimuli adequate: messages/effects span a meaningful range, not a restricted set that inflates or deflates r? | |
| 5.4 | Uncertainty reported (CI for r / effect), not point estimate alone? | |
| 5.5 | Calibration/bias examined, not correlation alone (a high r can coexist with large systematic overestimation)? | |
| 5.6 | All models/conditions/subgroups run are reported; subgroup accuracy gaps not selectively shown? | |
| 5.7 | Effect sizes in simulated and human arms computed comparably (same metric, same contrast)? | |

*High-risk examples:* r over n = 5 messages with no CI; only best model
reported; correlation claimed as "accuracy" while simulated effects are
2–3× human effects and this is unexamined (cf. large-scale replication
finding in competitor scan).

## 7. Domain 6 — Flow, timing & applicability

| # | Signalling question | Yes / No / Unclear |
|---|---|---|
| 6.1 | Timing coherent: human data, model version, and simulation dates allow the claimed prediction direction (not postdiction of already-published results presented as prediction)? | |
| 6.2 | All included messages/experiments/conditions accounted for in the analysis (no unexplained dropouts between design and results)? | |
| 6.3 | Setting/domain matches the claim (e.g. health-message conclusions drawn from health messages, not only political vignettes)? | |

**Applicability judgement** (separate from bias): population / domain /
model-generation match to the review question and to the health-communication
subgroup specifically.

## 8. Overall judgement algorithm

- **Low risk overall:** all domains Low.
- **Some concerns overall:** ≥1 domain Some concerns, none High.
- **High risk overall:** ≥1 domain High (in particular any automatic-High
  item: 3.4 calibration leakage; 1.1 different stimuli; 2.5 fine-tuning on
  evaluation data).
- Do **not** average domains or compute a score. Report the domain profile.
- Overall judgement feeds sensitivity analysis (exclude High; see analysis
  plan), **not** eligibility — high-RoB studies stay in the primary analysis.

## 9. Summary table shell (one row per study/condition)

| Study | D1 Human benchmark | D2 Model/version | D3 Prompt/persona | D4 Sampling/runs | D5 Outcome/analysis | D6 Flow/timing | Overall | Applicability |
|---|---|---|---|---|---|---|---|---|
| (example) Author Year | Low | Some concerns | High | Some concerns | Low | Low | **High** | Low concern |

Traffic-light figure (green/amber/red) to be generated from this table at
manuscript stage; the table above is the source of truth.

## 10. Per-assessment record fields

```csv
study_id,condition_id,assessor,assessment_date,form_version,
d1_judgement,d2_judgement,d3_judgement,d4_judgement,d5_judgement,
d6_judgement,overall_judgement,applicability_judgement,
signalling_answers,support_quotes_locators,consensus_notes
```

`signalling_answers` stored as structured Yes/No/Unclear per item
(1.1–6.3) so reporting-completeness (e.g. % studies reporting verbatim
prompts, model snapshot, temperature) can be summarised as a review finding
in its own right.

## 11. Sign-off

- [ ] Pilot assessments done; domain-judgement agreement reported
- [ ] Form version locked: ____ · Date: ____
- [ ] Manuscript wording agreed: "adapted QUADAS-2-like tool", not validated, no summary score
