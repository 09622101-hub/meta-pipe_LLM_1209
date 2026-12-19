# Accuracy of large language model persona simulation in predicting human responses to persuasive messages and experimental effects: a cross-domain meta-analysis

## PILOT DRAFT — NOT FOR SUBMISSION OR CITATION

> **Pilot status (read first).** This manuscript pilots the full review
> pipeline (protocol → search → screening → extraction → risk of bias →
> meta-analysis → reporting) on an incomplete evidence base. The formal
> search is **incomplete**: Scopus, Embase, PsycINFO, Web of Science and ACM
> Digital Library manual exports are missing, the preprint search was
> targeted rather than exhaustive, and backward citation searching is
> pending. Screening, extraction and risk-of-bias assessment were performed
> as a **single-agent dual-role simulation** (one AI agent role-playing two
> reviewers/extractors), **not** independent human dual screening/extraction.
> No full texts were retrieved; extraction is from abstracts/source-checked
> summaries. **Registration is deferred** (OSF recommended; no registration
> has been submitted). All counts, pooled estimates and conclusions below
> are pilot values that will change — potentially substantially — after the
> formal search and human verification. Structure follows PRISMA 2020;
> AI use is disclosed under RAISE principles (see "AI use disclosure").

**Date of pilot draft:** 20 December 2026
**Protocol files:** `01_protocol/` (PICO, eligibility, outcomes, search plan,
registration recommendation) · **Analysis plan:** `06_analysis/analysis-plan.md`
(v0.1) · **Analysis code and outputs:** `06_analysis/analysis.py`,
`forest_data.csv`, `pooled_summary.csv`, `results.md`

---

## Abstract

**Background.** Large language models (LLMs) are increasingly used as
simulated respondents — persona/role simulation, "silicon sampling",
synthetic respondents and agents — and, distinctly, as calibrated predictors
seeded with a small number of human ratings, to forecast how humans will
respond to persuasive messages and experimental manipulations. Whether such
simulation is accurate enough to inform message pretesting, including in
health communication, is unclear, and headline correlations may not
generalise across domains, methods or population subgroups.

**Objectives.** To estimate, cross-domain with health communication as a
prespecified subgroup, the correlation between LLM-simulated/predicted and
human-observed responses to the same persuasive messages or experimental
manipulations, and to test simulation type (persona simulation vs calibrated
prediction) as a prespecified moderator.

**Methods (pilot).** Empirical validation studies comparing LLM persona
simulation, silicon sampling, synthetic respondents, LLM agents or calibrated
LLM prediction against human responses to the same messages/manipulations,
reporting extractable accuracy, in English or Chinese with no date limit,
were eligible. The pilot searched PubMed (API) and targeted web/preprint
sources; five further databases await manual export. A pilot set of 30
records (20 web/preprint candidates, 10 PubMed top candidates) was screened
in a single-agent dual-role simulation. Pearson-type correlations were
Fisher-z transformed (variance 1/(*n*−3), *n* = paired units) and pooled with
random-effects models (REML primary, DerSimonian–Laird check), Hartung–Knapp
confidence intervals and prediction intervals, with prespecified sensitivities
(one effect per study; exclude calibrated prediction; health subgroup
descriptive if k < 3 studies).

**Results (pilot).** Of 30 pilot records, 11 were excluded at
title/abstract, 2 await full text and 17 were included at abstract/title
level (5 health/mixed-health). Thirteen effect rows were extracted from 7
studies; only **5 effects from 3 studies** were Fisher-z-ready. Pooling all
five (Sheeran et al. 2024 health perceived-message-effectiveness, calibrated,
*r* = 0.84/0.53/0.83; Dillion et al. 2023 moral scenarios, calibrated,
*r* = 0.95; Ashokkumar/Hewitt working paper experimental effects, persona,
*r* = 0.85) gave pooled *r* = 0.84 (REML Hartung–Knapp 95% CI 0.58–0.94;
95% prediction interval −0.31 to 0.99; I² = 98.3%), with Sheeran dependency
unmodelled. One effect per study gave *r* = 0.90 (HK 95% CI 0.52–0.98;
prediction interval essentially −1 to 1; I² = 97.5%). Excluding calibrated
prediction left a single persona effect (*r* = 0.85, 95% CI 0.82–0.87;
k = 1, no pooling). The health subgroup comprised one study and is reported
descriptively (*r* = 0.53–0.84 by modality). Non-poolable extracted effects
included substantially lower accuracy signals (e.g. average *r* = 0.197
across 164 outcomes in Peng et al.; subgroup *r* down to 0.02), indicating
upward selection into the poolable set.

**Conclusions (pilot).** In this incomplete pilot, high headline correlations
coexist with extreme heterogeneity, uninformative prediction intervals, and
an evidence base in which calibrated prediction — not persona simulation —
supplies almost all poolable health-relevant data. No defensible pooled
estimate of persona-simulation accuracy, or of health-communication accuracy,
can yet be reported. Completing the formal search, human dual
screening/extraction with full texts, and per-outcome/subgroup data
retrieval are prerequisites for the formal review. Registration is deferred.

**Keywords:** large language model; persona simulation; silicon sampling;
synthetic respondents; calibrated prediction; perceived message effectiveness;
health communication; meta-analysis; Fisher z; PRISMA 2020

---

## 1. Introduction

### 1.1 Rationale

Pretesting persuasive messages with human participants is slow and expensive,
and experimental effects are costly to replicate. LLMs offer an attractive
shortcut: prompt a model to role-play members of a target population
(persona simulation, silicon sampling, synthetic respondents, LLM agents) or
seed it with a few human ratings and ask it to predict the rest (calibrated
prediction), then use the simulated responses to rank messages, forecast
experimental effects, or screen ideas before human testing. The distinction
between these two approaches is fundamental. Persona simulation asks the
model to *be* the respondent; calibrated prediction asks it to *predict*
respondents, anchored on observed human data. Conflating them overstates what
either method has demonstrated.

The most cited health-communication precedent is calibrated, not persona-based:
Sheeran et al. (*JAMA Pediatrics*, 2024) seeded GPT-4 with a small number of
human perceived message effectiveness (PME) ratings and predicted the
remaining ratings with correlations up to *r* = 0.84. That result is
frequently invoked to justify LLM persona simulation of message responses —
including, in the motivating application for this review, simulation of
Taiwanese adolescents' and adults' responses to heated-tobacco health
messages — although it does not itself test persona role-play. Elsewhere,
validation studies report a wide spread of accuracy: near-perfect
correlations for some rating tasks, modest average correlations across many
outcomes, and marked accuracy gaps for demographic and political subgroups.
Single-study headlines therefore cannot answer the practical question: *how
accurately, on average and in a new setting, does LLM simulation predict
human responses — and does the answer differ for persona simulation versus
calibrated prediction, and for health communication versus other domains?*

A cross-domain meta-analysis with health communication as a prespecified
subgroup is needed because (i) health-specific validation studies are few,
so health conclusions must borrow strength transparently rather than by
analogy; (ii) method (persona vs calibrated), domain, outcome type and
population subgroup are plausible effect modifiers that single studies cannot
disentangle; and (iii) correlation alone is an incomplete accuracy metric —
calibration slope, mean bias, effect-size overestimation and subgroup gaps
determine whether simulated rankings can be trusted for decisions.

### 1.2 Objectives

1. Estimate the average correlation (Fisher-z, back-transformed to *r*)
   between LLM-simulated/predicted and human-observed responses to the same
   persuasive messages or experimental manipulations, across domains.
2. Estimate accuracy separately by simulation type (persona simulation vs
   calibrated prediction vs agent) and for the prespecified health
   communication subgroup versus other domains, testing subgroup differences
   by interaction when study numbers permit.
3. Summarise secondary accuracy dimensions: rank correlation, direction
   agreement, calibration slope/intercept, mean bias, simulated-to-human
   effect-size ratio, and within-study subgroup accuracy gaps.
4. Identify design features associated with accuracy (persona richness,
   calibration seeding, model family/generation, outcome type, human sample)
   to inform validation design for applied message pretesting.

This pilot draft addresses objectives 1–2 only to the extent the incomplete
pilot data allow, and reports objectives 3–4 narratively where extracted.

## 2. Methods

Methods below describe the planned formal review (protocol and analysis plan
v0.1, 20 December 2026) and, in each subsection, what was actually done in
this pilot. Deviations forced by pilot scale are stated explicitly.

### 2.1 Eligibility criteria

**Include:** empirical studies comparing LLM persona/role simulation, silicon
sampling, synthetic respondents, LLM agents, or calibrated LLM prediction
against human responses to the *same* persuasive messages or experimental
manipulations, reporting extractable accuracy (correlation, rank correlation,
effect sizes in both arms, or agreement). Any domain; health communication
coded as a prespecified subgroup. Language: English and Chinese. Date: no
limit (inception to formal search date). Calibrated prediction
(Sheeran-type) is included but coded separately from persona simulation
throughout.

**Exclude:** LLM as persuader/chatbot intervention on humans without a
simulated-respondent benchmark; LLM-generated message quality rated by humans
only (wrong direction of comparison); pure simulation without a human
comparator; reviews (reference lists checked); benchmarks without a
persuasion or experimental-effect outcome. The borderline category —
survey choice/intention/distribution mimicry without a message or
experimental manipulation (exclusion code E4) — was the main calibration
issue in pilot screening (see §3.1) and must be resolved by human screeners
before formal screening.

### 2.2 Information sources and search strategy

Planned sources: PubMed, Scopus, Embase, PsycINFO, Web of Science, ACM
Digital Library, arXiv/medRxiv/SocArXiv/OSF preprints, and backward citation
searching of silicon-sampling systematic reviews. Core concept structure:
(LLM OR GPT OR "large language model") AND (persona OR "silicon sampling" OR
"synthetic respondent*" OR "simulated participant*" OR agent*) AND
(predict* OR mimic* OR replicat* OR validat*) AND (persuas* OR message* OR
experiment* OR "health communication"). No randomised-trial filter
(validation-study designs).

**Pilot execution (20 December 2026).** PubMed was searched via API
(seven queries; hit counts 1–414 per query; 629 unique PMIDs across queries
in `02_search/round-01/pubmed-results.md`), and targeted web/preprint
searching retained 20 candidate records with source-checked
abstract-level information (`web-candidates.md`). Scopus API access returned
403 (entitlement insufficient); Embase, PsycINFO, Web of Science and ACM
have no available connector and require manual institutional export.
Preprint searching was targeted, not exhaustive; backward citation searching
is pending. A count inconsistency between search files (152 retrieved / 151
deduplicated in the round-01 log vs 629 unique PMIDs across PubMed queries)
must be reconciled before PRISMA counts are reported as final. **The pilot
screening set (30 records) is therefore a convenience pilot set, not the
formal search yield.**

### 2.3 Selection process

Planned: independent dual human title/abstract and full-text screening with
adjudication, after calibration on the E4 borderline.

**Pilot execution:** single-agent dual-role simulation — one AI agent
role-playing a strict reviewer (A) and a lenient reviewer (B) over the 20 web
candidates (title/abstract level) and 10 PubMed top candidates (title only,
no abstracts in pilot files), with simulated adjudication. This pilots the
forms and surfaces disagreement points; it is **not** independent dual
screening and no reliability claim is made from it. No full texts were
retrieved in the pilot.

### 2.4 Data collection process and data items

Planned: independent dual human extraction with source locators/support
quotes, adjudication, and a frozen analysis dataset. Items include study and
benchmark identifiers; domain/health topic; human sample (age group,
WEIRD/non-WEIRD, participant *n*); paired-unit definition and *n*; model
family/version/snapshot, temperature, prompt verbatim availability; simulation
type, persona richness, calibration seeding (number/type of seed items and
their exclusion from evaluation); outcome type; effect size(s) with metric
type and source (reported/derived/digitised); calibration slope/intercept,
mean bias, direction agreement, effect-size ratio; subgroup effects;
selective-reporting signals; funding/conflicts as reported.

**Pilot execution:** dual extraction simulation (Extractor 1/2) for the 7
included studies with extractable *r* in the source checked, adjudicated into
`05_extraction/effects.csv` (13 effect rows) with a discrepancy log. Ten
included studies without extractable *r* in the source checked await
full-text extraction or author contact. Version control was applied where
sources conflicted (e.g. Ashokkumar/Hewitt working paper vs Nature version;
see Table 1 notes).

### 2.5 Risk-of-bias assessment

A pilot adapted QUADAS-like tool (`05_extraction/rob-form.md`) rates six
domains — D1 human benchmark, D2 model/version reporting, D3 prompt/persona
(including calibration leakage: seed items must be excluded from evaluation),
D4 sampling/runs, D5 outcome/analysis (including selective/maximum reporting),
D6 flow/timing — as Low / Some concerns / High, with a separate applicability
judgement for the health-communication question. No summary score is computed.
Planned formal assessment is independent dual human assessment with support
quotes from full text. **Pilot execution:** single-agent assessment from
source-checked summaries only; most signalling items are Unclear without full
text, so pilot judgements are predominantly "Some concerns" and are reported
for pipeline purposes only.

### 2.6 Effect measures

Primary effect: Pearson correlation *r* between LLM-predicted/simulated and
human-observed values across paired units (message ratings, condition means
or experimental effects). *n* is the number of paired units correlated — not
the human participant *n* and not the simulated persona *n*; effects whose
paired-unit *n* cannot be established are excluded from the primary pool
(narrative synthesis/author contact), never imputed from participant *n*.
Spearman correlations form a separate secondary outcome; partial/adjusted
correlations are excluded from the primary estimand; tetrachoric correlations,
average correlations across outcomes, and best-cell selections are not pooled
as Pearson *r*. Secondary outcomes are listed in §1.2 (objective 3) with
analysis rules in the analysis plan.

### 2.7 Synthesis methods

Fisher-z transformation *z* = atanh(*r*), Var(*z*) = 1/(*n* − 3); pooled *z*
back-transformed with tanh. Random-effects pooling throughout; τ² by REML
(primary) with DerSimonian–Laird as a check; Hartung–Knapp 95% confidence
intervals with the modified Knapp–Hartung SE floor; 95% prediction intervals
μ̂ ± *t*_{k−2}·√(τ² + SE(μ̂)²). Heterogeneity reported as Q, τ²/τ and I² (with
the caveat that I² for correlations is heavily driven by paired-unit *n*).
The planned primary model for the formal review is a three-level
random-effects model (effects nested in studies) with cluster-robust standard
errors, because studies contribute multiple dependent effects sharing one
human benchmark. Prespecified subgroups/moderators: simulation type and
domain (health vs other) as hypothesis-testing; persona richness, calibration
seeding, model family/generation, year, outcome type, human sample, prompt
transparency and risk of bias as exploratory. Subgroup differences are tested
by interaction, never by comparing significance across subgroups;
meta-regression only with ≥10 studies per covariate; strata with <3 studies
are described, not pooled or tested; if <3 independent studies overall, no
pooled estimate. Prespecified sensitivities include: exclude calibrated
prediction; exclude preprints; exclude high risk of bias / calibration
leakage; one effect per study (prespecified hierarchy) vs three-level model;
leave-one-study-out; exclude derived/digitised *r* and *n* < 10; alternative
τ² estimator and interval method. Funnel-plot/small-study-effect assessment
only if k ≥ 10.

**Pilot execution and deviation.** With 5 Fisher-z-ready effects from 3
studies, the three-level/cluster-robust model is not informatively estimable.
The pilot therefore fits two-level random-effects models in Python
(`06_analysis/analysis.py`; REML by restricted-likelihood maximisation, DL,
modified Hartung–Knapp, prediction intervals as above) to (a) all five
effects — explicitly violating independence because Sheeran contributes three
effects, two sharing one benchmark — and (b) prespecified sensitivities:
one effect per study (Sheeran headline effect; alternative Sheeran selections
shown), exclude calibrated prediction, health subgroup descriptive only
(k = 1 study), and leave-one-study-out influence diagnostics. No moderator,
meta-regression or reporting-bias analysis was attempted. This deviation is
logged here and in `06_analysis/results.md`; the formal analysis must use the
planned model (or a one-effect-per-study primary) on the completed dataset.

### 2.8 Certainty of evidence

GRADE is not directly validated for prediction-accuracy meta-analysis. If a
certainty summary is presented in the formal review it will be labelled an
adapted GRADE-like judgement (risk of bias, inconsistency via prediction
interval width, indirectness/applicability, imprecision, reporting bias) with
rationale per domain. No certainty rating is assigned in this pilot; the
pilot evidence would plainly be of very low certainty for any applied claim.

### 2.9 Registration and protocol

Registration is **deferred** by decision of the review lead
(20 December 2026). OSF Registries is the recommended registry for this
cross-domain methods question; PROSPERO would be appropriate only if scope
were narrowed to health outcomes. The protocol/analysis plan (v0.1) should be
locked and registered before formal screening, with a competitor scan re-run
immediately beforehand given the speed of the field. Any post-registration
change will be a dated deviation, not a silent edit.

## 3. Results (pilot)

### 3.1 Study selection

Pilot PRISMA counts (convenience pilot set; **not** formal search yield):

| Stage | n |
|---|---:|
| Pilot records screened (20 web/preprint + 10 PubMed top candidates) | 30 |
| Duplicates within pilot set | 0 |
| Excluded at title/abstract (adjudicated simulation) | 11 (E1 wrong direction = 5, E4 no eligible outcome = 5, E5 review = 1) |
| Awaiting full text | 2 |
| Included at abstract/title level | 17 |
| Included with extractable *r* in source checked | 7 studies (13 effect rows) |
| Included without extractable *r* (full text/author contact needed) | 10 studies |
| Fisher-z-ready effects (Pearson-type *r* + paired-unit *n*) | 5 effects, 3 studies |

Simulated reviewer agreement was 76.7% (κ = 0.60) for three-category
decisions and 80.0% (κ = 0.55) for binary retrieve-vs-exclude; disagreements
(7/30) concentrated on the E4 survey-mimicry borderline (e.g. Argyle et al.
adjudicated include under a "choice" criterion; Bisbee, Santurkar and
Marciaga et al. adjudicated exclude) and on title-only PubMed records. These
figures describe the simulation, not human inter-rater reliability, but they
identify E4 calibration as the key decision for human screeners. No PubMed
top candidate was included at title level; two await full text
(personality-tailored persuasion, PMID 41696465; AI agents sensitive to
nudges, PMID 42296359). A formal PRISMA flow diagram will replace this table
after the completed search; pilot counts must not be reported as final.

### 3.2 Study characteristics

Seventeen studies were included at abstract/title level: 5 health/mixed-health
(Sheeran 2024, calibrated; Han 2026, Xu 2026, Khaokaew 2025, persona;
Wang 2026, mixed-domain direct rating) and 12 other-domain (persona,
calibrated/fine-tuned, and elicitation variants across politics, marketing/
consumer, psychology/social and experimental-effect replication). Table 1
summarises the 7 studies with extracted effects; the remaining 10 included
studies (Han, Xu, Khaokaew, Wang, Aher, Cui, Park, Toubia, Maier, Brand)
reported no extractable correlation in the source checked and are not
characterised further here to avoid fabrication from titles/abstracts alone.
Full characteristics (model/version, persona richness, prompts, human samples)
require full-text extraction.

**Table 1. Extracted effects (adjudicated pilot extraction; source-checked
summaries, no full texts retrieved).**

| Study (identifier as recorded) | Domain / method | Effect(s) extracted | In Fisher-z pool? |
|---|---|---|---|
| Sheeran et al. 2024 (DOI 10.1001/jamapediatrics.2024.0274) | Health / calibrated | Text messages *r* = 0.84, *n* = 38; ads text-only *r* = 0.53, *n* = 202; ads text+image *r* = 0.83, *n* = 202 (same benchmark as text-only) | Yes (3 effects, dependent) |
| Dillion et al. 2023 (*Trends in Cognitive Sciences* 27(7)) | Other / calibrated | Moral scenarios *r* = 0.95, *n* = 464 evaluated (16 conditioning scenarios excluded); *r* type to verify | Yes |
| Ashokkumar et al. 2026 / Hewitt et al. working paper (DOI 10.1038/s41586-026-10742-x) | Other / persona | Experimental effects overall *r* = 0.85, *n* = 476 (working-paper version; Nature version 469 effects, *r* not in abstract); unpublished subset *r* = 0.90, *n* not reported | Yes (overall only) |
| Bhattacharyya et al. 2026 (ICLR 2026 proceedings) | Other / persona | Webpage likability age 18–24: males *r* = 0.71, females *r* = 0.69, paired-unit *n* not reported; age 55+ *r* = 0.22–0.25 (range) | No (*n* missing; subgroup) |
| Argyle et al. 2023 (DOI 10.1017/pan.2023.2) | Other / persona | Vote-choice tetrachoric *r* = 0.90 (2012), 0.92 (2016), 0.94 (2020); pure-independent subgroups 0.31, 0.41, 0.02; *n* not reported | No (tetrachoric; *n* missing) |
| Peng et al. 2025 (arXiv:2509.19088) | Other / persona | Average *r* = 0.197 across 164 outcomes / 19 studies | No (average correlation; needs per-outcome data) |
| Cho & Lee 2026 (SSRN abstract 7212319) | Other / persona | Best part-worth *r* = 0.72 (best of 21 cells; below 0.80 threshold), paired-unit *n* not reported | No (*n* missing; best-cell) |

### 3.3 Risk of bias (pilot)

Pilot overall judgements (source-checked information only; mostly
Unclear-driven): Sheeran, Dillion, Ashokkumar/Hewitt and Peng — Some concerns;
Bhattacharyya, Argyle and Cho & Lee — High, in each case driven by Domain 5
(selective/maximum reporting: headline subgroup *r* masking older-age
*r* = 0.22–0.25; whole-sample tetrachoric *r* masking pure-independent
*r* down to 0.02; best-of-21-cells *r* below the prespecified threshold).
Applicability concern was rated high for non-health studies with respect to
the health subgroup question only. Notably, all three High-risk studies
contributed **no** pooled effects, so the pilot pool is cleaner than the
underlying extracted evidence. Formal judgements require full texts and
dual human assessment; no risk-of-bias sensitivity analysis is meaningful at
pilot scale beyond this observation.

### 3.4 Individual study results (poolable effects)

| ID | Effect | *r* | *n* | Fisher *z* (SE) | 95% CI for *r* | Weight, primary REML |
|---|---|---:|---:|---|---|---:|
| E01 | Sheeran text messages (health, calibrated) | 0.84 | 38 | 1.221 (0.169) | 0.71–0.91 | 18.2% |
| E02 | Sheeran ads text-only (health, calibrated) | 0.53 | 202 | 0.590 (0.071) | 0.42–0.62 | 20.3% |
| E03 | Sheeran ads text+image (health, calibrated) | 0.83 | 202 | 1.188 (0.071) | 0.78–0.87 | 20.3% |
| E09 | Dillion moral scenarios (other, calibrated) | 0.95 | 464 | 1.832 (0.047) | 0.94–0.96 | 20.6% |
| E10 | Ashokkumar/Hewitt experimental effects (other, persona) | 0.85 | 476 | 1.256 (0.046) | 0.82–0.87 | 20.6% |

Forest-plot data are provided in `06_analysis/forest_data.csv`; a forest plot
figure will be generated for the formal review (a pilot figure would invite
over-interpretation of five dependent effects).

### 3.5 Synthesis results

**Table 2. Pilot pooled estimates (Fisher-z random effects; Hartung–Knapp CIs).**

| Analysis | Effects / studies | Pooled *r* (REML) | HK 95% CI | 95% prediction interval | τ² | I² |
|---|---|---:|---|---|---:|---:|
| Primary pilot: all Fisher-z-ready effects (dependency unmodelled) | 5 / 3 | 0.84 | 0.58–0.94 | −0.31 to 0.99 | 0.194 | 98.3% |
| Sensitivity: one effect per study (Sheeran headline E01) | 3 / 3 | 0.90 | 0.52–0.98 | −1.00 to 1.00 | 0.115 | 97.5% |
| Sensitivity: one per study, Sheeran = E03 (text+image) | 3 / 3 | 0.89 | 0.50–0.98 | −1.00 to 1.00 | 0.123 | 98.0% |
| Sensitivity: one per study, Sheeran = E02 (text-only) | 3 / 3 | 0.84 | −0.30 to 0.99 | −1.00 to 1.00 | 0.382 | 99.1% |
| Exclude calibrated (persona-only) | 1 / 1 | — (single effect *r* = 0.85, 95% CI 0.82–0.87) | — | — | — | — |
| Health subgroup | 3 / 1 | — descriptive only: *r* = 0.53–0.84 by modality (Sheeran) | — | — | — | — |
| Calibrated stratum | 4 / 2 | — descriptive only: *r* = 0.53–0.95 | — | — | — | — |

DerSimonian–Laird point estimates were virtually identical (primary
*r* = 0.84, HK 95% CI 0.55–0.95, τ² = 0.230; one-per-study *r* = 0.90,
HK 95% CI 0.42–0.99, τ² = 0.152). Heterogeneity was extreme in every pool
(Q = 231.79, df = 4 for the primary pool; Q = 80.79, df = 2 for
one-per-study; both p < 10⁻¹⁷; I² ≥ 97.5%). Near-equal REML weights
(18–21%) confirm that τ² dominates within-effect variance: the pooled value
approximates a simple average of five disparate effects. Prediction
intervals — the relevant interval for "how well would this work in my
setting?" — span from negative to near-perfect correlation even before
correcting for dependency, and are essentially the full [−1, 1] range at
k = 3 studies. **No subgroup-difference or moderator test was performed**
(k below prespecified thresholds in every stratum).

### 3.6 Sensitivity and influence analyses

Leave-one-study-out diagnostics (from the all-effects set; each omission
leaves two studies, so these are diagnostics, not estimates): omitting
Sheeran, *r* = 0.91 (HK 95% CI −0.97 to 1.00); omitting Dillion, *r* = 0.78
(0.49–0.92); omitting Ashokkumar/Hewitt, *r* = 0.84 (0.37–0.97). Dillion's
*r* = 0.95 is the most influential single effect. Heterogeneity remained
I² ≥ 95% under every omission and every Sheeran selection. The decisive
sensitivity is conceptual rather than statistical: excluding calibrated
prediction — the persona-only estimand that motivates most applied use —
leaves a single non-health effect and no pool at all.

### 3.7 Reporting biases

Not assessable in the pilot (k < 10; no funnel plot or small-study-effect
test, per plan). The larger suspected bias is within-study selective
reporting (best prompt/model/subgroup/cell), for which the pilot extraction
already contains three Domain-5 High-risk examples (Table 1) and a
selection-into-poolability gradient: every non-poolable extracted signal
(Peng average *r* = 0.197; Argyle pure-independent *r* down to 0.02;
Bhattacharyya older-age *r* = 0.22–0.25; Cho & Lee best cell *r* = 0.72
below threshold) lies below every pooled effect except Sheeran text-only
ads. A formal analysis pooling only conveniently reported Pearson *r* with
paired-unit *n* would therefore overstate accuracy.

### 3.8 Certainty of evidence

Not rated in the pilot (see §2.8). For the avoidance of doubt: incomplete
search, simulated screening/extraction, no full texts, three pooled studies,
extreme inconsistency and indirectness for health/persona questions would
place any pilot claim at very low certainty.

## 4. Discussion

### 4.1 Summary of pilot evidence

This pilot successfully exercised the review pipeline and, in doing so,
demonstrated why its own headline numbers must not be used. Five poolable
effects yield pooled correlations of 0.84–0.90 depending on dependency
handling, but with I² ≈ 98%, prediction intervals covering most of the
correlation range, and a composition — four calibrated effects and one
persona effect, one health study and two non-health studies — that does not
match the questions practitioners ask. The prespecified sensitivities are the
result: persona-only accuracy cannot be pooled (k = 1, non-health); health
accuracy cannot be pooled (k = 1 study, calibrated); and within that single
health study, accuracy fell from *r* = 0.83–0.84 to *r* = 0.53 when
advertisements were presented text-only rather than text+image. Accuracy in
this literature, as far as the pilot can see, is a property of a
method × domain × modality × subgroup combination, not of "LLM simulation"
in general.

### 4.2 Interpretation in context

Three patterns from the wider extracted set (including non-poolable effects)
qualify any optimism from the pooled values. First, **averaging over many
outcomes deflates accuracy**: Peng et al.'s average *r* = 0.197 across 164
outcomes in 19 preregistered studies is incompatible with a general
*r* ≈ 0.85 expectation and suggests headline effects are selected from
favourable tasks, models or conditions. Second, **whole-sample accuracy
masks subgroup failure**: Argyle et al.'s tetrachoric *r* = 0.90–0.94
coexists with pure-independent *r* = 0.31/0.41/0.02, and Bhattacharyya et
al.'s young-adult *r* ≈ 0.70 with older-age *r* = 0.22–0.25. For health
communication — where the audiences of greatest concern (adolescents, older
adults, minority or politically distinct groups) are exactly those a
simulation must not misrepresent — subgroup gaps are a primary safety
outcome, not a secondary curiosity. Third, **correlation is not
calibration**: the sole poolable persona study is flagged for systematic
effect-size overestimation despite *r* = 0.85, and no pooled effect carried
extractable calibration slope or mean bias. Simulated rankings may be useful
for triage while simulated effect magnitudes remain untrustworthy for
decisions. The formal review's secondary outcomes (calibration, bias,
effect-size ratio, direction agreement, subgroup gap) are therefore as
important as the primary correlation.

### 4.3 Implications for heated-tobacco message pretesting and the planned Kyoto-linked project

The motivating application — using LLM simulation to anticipate Taiwanese
adolescents' and adults' responses to heated-tobacco health messages, in the
context of a planned Kyoto University Language Media Processing Lab-linked
project — should be designed around what this pilot actually shows:

1. **Do not cite Sheeran *r* = 0.84 as persona-simulation evidence.** It is
   calibrated prediction: GPT-4 seeded with a few human PME ratings, with
   seed items excluded from evaluation. A defensible heated-tobacco design
   mirrors that structure — collect human PME ratings for a seed subset of
   messages, predict held-out messages, and report accuracy on the held-out
   set — rather than asking unseeded personas to impersonate adolescents.
2. **Human validation is the study, not an optional check.** Given health
   k = 1 (calibrated) and persona health PME k = 0 in the poolable pilot
   set, any Taiwan heated-tobacco application is itself a validation study
   requiring a human PME benchmark, prespecified accuracy thresholds, and
   calibration/bias reporting before simulated rankings inform message
   selection. Simulated respondents must not replace human pretesting with
   adolescents.
3. **Prespecify modality and subgroup analyses.** The Sheeran text-only
   drop (*r* = 0.53) warns that text-only simulation of multimodal messages
   (packaging, social-media creative, video) may fail; adolescent vs adult
   accuracy must be estimated separately, in Chinese-language messages,
   given the subgroup gaps seen in other domains. Age is an effect modifier
   to test, not a persona prompt detail.
4. **Use simulation for triage, with decision rules stated in advance.**
   Even a well-calibrated *r* ≈ 0.8 supports ranking/screening messages for
   human testing, not estimating population PME or behavioural effects.
   Effect-size overestimation in the persona literature reinforces this
   boundary.
5. **Value of the Kyoto placement, judged by this evidence gap, lies in
   validation methodology** — calibration design, persona/agent evaluation,
   subgroup fairness analysis and NLP methods training — rather than in
   access to a simulation technique that could be run anywhere. The pilot
   meta-analysis itself (search, extraction, Fisher-z synthesis) was
   completed without specialist infrastructure; what it cannot supply is
   the human benchmark data and methodological supervision a credible
   validation study needs. A small adult pilot with human PME ratings,
   conducted before committing to the full project, would directly test
   feasibility of the calibrated design in the target language and topic.

### 4.4 Limitations

Pilot limitations are extensive and stated here so they cannot be detached
from the results: (1) formal search incomplete — five databases unsearched,
preprints targeted only, no backward citation, PubMed counts unreconciled;
the 30-record pilot set is a convenience sample and selection bias is
unquantifiable. (2) Screening, extraction and risk-of-bias assessment were
single-agent dual-role simulations without full texts; every decision and
value requires human verification, and *r* type (Dillion, Ashokkumar),
paired-unit *n* (Bhattacharyya, Argyle, Cho & Lee), per-outcome data (Peng)
and version-specific effects (Ashokkumar Nature vs working paper) remain
unverified. (3) Ten of 17 included studies contributed no extractable effect;
their results could materially lower (or raise) pooled accuracy.
(4) The primary pool violates independence (dependent Sheeran effects) and
the planned three-level/cluster-robust model was not fitted; intervals are
optimistic. (5) k = 3 studies makes τ², Hartung–Knapp intervals and
prediction intervals unstable — correctly wide, but not informative.
(6) English/Chinese language restriction and the E4 eligibility borderline
may exclude relevant validation designs; Chinese-language database coverage
is not yet operationalised in the search. (7) No calibration, bias,
direction-agreement or subgroup-gap synthesis was possible from pilot
extraction. (8) Registration is deferred, so prespecification rests on dated
protocol files rather than a public timestamp. None of these limitations is
remediable by re-analysis; they require completing the review.

### 4.5 Conclusions

LLM calibrated prediction can rank health messages impressively under
favourable conditions, and one large persona study reports high correlation
with experimental effects — but this pilot finds no poolable evidence base
yet for persona-simulation accuracy in health communication, extreme
heterogeneity across the few poolable effects, and multiple lower-accuracy
signals excluded from pooling by reporting format rather than by relevance.
The formal review — completed search, registered protocol, human dual
screening/extraction with full texts, per-outcome and subgroup data, and
dependency-aware synthesis with calibration outcomes — is required before
any pooled accuracy claim, and before LLM simulation is used to pretest
heated-tobacco or other health messages beyond hypothesis generation and
triage for human testing.

## 5. Other information

**Registration:** deferred (20 December 2026); OSF recommended, not yet
submitted. No registration number exists; none should be cited.
**Protocol:** `01_protocol/` and `06_analysis/analysis-plan.md` v0.1 in the
project repository; deviations logged in the analysis plan (§11) and §2.7
above. **Funding:** none recorded for this pilot draft; to be completed by
the review lead. **Competing interests:** none recorded; to be completed by
the review lead. **Data and code availability:** pilot extraction
(`05_extraction/effects.csv`), screening files (`03_screening/`), search logs
(`02_search/round-01/`), analysis code (`06_analysis/analysis.py`) and outputs
(`forest_data.csv`, `pooled_summary.csv`, `results.md`) are retained in the
project directory; public archiving to accompany registration.
**Author contributions:** to be completed by the human review team; AI
contributions are disclosed below and do not constitute authorship.

### AI use disclosure (RAISE principles)

Consistent with RAISE (Responsible AI in Evidence Synthesis) guidance, AI use
in this pilot is disclosed by stage, with human accountability retained by
the review lead. An AI assistant (Muse) was used to: draft the protocol,
eligibility criteria, search plan and analysis plan; execute PubMed API and
targeted web/preprint searching; perform screening, extraction and
risk-of-bias assessment as an explicitly labelled **single-agent dual-role
simulation** (not independent human dual review); write and run the Fisher-z
meta-analysis code; and draft this manuscript, including the heated-tobacco/
Kyoto implications section, from the project files. AI outputs were treated
as drafts requiring human verification: no AI screening decision, extracted
value, risk-of-bias judgement or pooled estimate in this pilot has been
verified against full texts by a human, and the manuscript is labelled
PILOT DRAFT — NOT FOR SUBMISSION OR CITATION for that reason. No AI system
is an author; responsibility for the formal review's methods, data and
conclusions rests with the human review team. For the formal review, AI use
(if any) in screening/extraction must be prespecified in the registered
protocol, validated against human decisions on a calibration set, logged
with tool/version/prompts, and reported per RAISE items; the present
simulation does not meet that standard and is reported only as a pilot of
forms and pipeline. Project files (search logs, reviewer/extractor CSVs,
discrepancy log, analysis code) constitute the audit trail for this pilot.

### PRISMA 2020 reporting note

Title, structured abstract, rationale, objectives, eligibility, information
sources, search strategy, selection, data collection, data items, risk of
bias, effect measures, synthesis methods, certainty approach, selection
results, characteristics, risk-of-bias results, individual and synthesis
results, sensitivity analyses, reporting-bias assessment, certainty,
discussion, limitations, conclusions, registration, protocol, funding,
competing interests and data/code availability are reported in the sections
above. Items that cannot be completed in a pilot — full search strategies
for unsearched databases, PRISMA flow diagram from the formal search,
excluded full-text list with reasons, formal certainty rating, and
registration number — are explicitly flagged as pending rather than omitted
silently, and must be completed for the formal report.

## References (pilot — as recorded in project files; verify at full-text stage)

Included studies with extracted effects:
Sheeran et al. 2024, *JAMA Pediatrics*, DOI 10.1001/jamapediatrics.2024.0274;
Dillion et al. 2023, *Trends in Cognitive Sciences* 27(7);
Ashokkumar et al. 2026 / Hewitt et al. working paper, DOI 10.1038/s41586-026-10742-x;
Bhattacharyya et al. 2026, ICLR 2026 proceedings;
Argyle et al. 2023, DOI 10.1017/pan.2023.2;
Peng et al. 2025, arXiv:2509.19088;
Cho & Lee 2026, SSRN abstract 7212319.

Other included studies (no extractable *r* in source checked):
Han et al. 2026, arXiv:2602.19403; Xu et al. 2026, DOI 10.1038/s44482-026-00026-6;
Khaokaew et al. 2025, arXiv:2504.08260; Wang et al. 2026 (manuscript PDF as
recorded); Aher et al. 2023, ICML 2023 PMLR 202; Cui et al. 2025, PMID 40634686;
Park et al. 2024, arXiv:2411.10109; Toubia et al. 2025, arXiv:2505.17479;
Maier et al. 2025, arXiv:2510.08338; Brand et al. 2023, rev. 2026,
DOI 10.2139/ssrn.4395751.

Methods: Page et al. PRISMA 2020 statement, *BMJ* 2021;372:n71.
DerSimonian & Laird, *Controlled Clinical Trials* 1986;7:177–188.
Hartung & Knapp, *Statistics in Medicine* 2001;20:3875–3889.
Higgins, Thompson & Spiegelhalter, *Journal of the Royal Statistical Society
A* 2009;172:137–159 (prediction intervals).
Full bibliographic details for included studies to be verified against full
texts in the formal review; no reference details beyond project records are
asserted here.

---

*End of pilot draft. Next steps: manual database exports; reconcile PubMed
counts; lock and register protocol (OSF); human dual screening calibration
(E4); full-text retrieval; human dual extraction and risk-of-bias assessment;
per-outcome/subgroup data; three-level/cluster-robust formal analysis.*
