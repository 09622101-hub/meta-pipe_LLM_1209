# Accuracy of large language model persona simulation in predicting human responses to persuasive messages and experimental effects: a cross-domain systematic review with narrative synthesis

## FORMAL-V1 DRAFT — MACHINE-SCREENED, PROVISIONAL, NOT FOR SUBMISSION OR CITATION

> **Status (read first).** This draft updates the earlier pilot with the
> formal-v1 full-text segment (20 December 2026): 89 reports sought for
> retrieval, 13 not retrieved, 76 assessed, 40 excluded and **36 studies
> included**. It is **not** a final systematic-review report. Full-text
> screening was a **single AI (machine) pass in 8 parallel batches — not
> independent dual human screening and not person+machine dual screening**;
> extraction was likewise a single machine pass with locators, not dual
> extraction, and numeric values still require human verification. The
> review lead's calibration check (50 title/abstract excludes plus
> include/maybe verification) is outstanding. PRISMA totals are provisional:
> ACM Digital Library was not searched, the OpenAlex/DBLP supplementary
> rerun is pending, 13 reports were not retrieved, and **registration is
> deferred** (OSF recommended; none submitted). **No pooled correlation is
> reported — formal deviation from the prespecified pooling rule**: 6 Fisher-z-ready effects from 3 studies were available, meeting the prespecified threshold of at least three independent studies; pooling was nevertheless not performed (see §2.7 deviation: the three studies fall in different simulation-type/domain strata and τ² estimation is unreliable at k=3).
> Earlier pilot counts (30 screened, 17 included) and pilot pooled
> estimates are superseded and must not be cited. Structure follows
> PRISMA 2020; AI use is disclosed under RAISE principles.

**Date of formal-v1 draft:** 20 December 2026
**Protocol files:** `01_protocol/` · **Screening:**
`03_screening/formal-v1/ft-screening/ft-screening-report.md` ·
**Extraction:** `05_extraction/formal-v1/extraction.csv` (102 effect rows,
36 studies) · **Analysis:** `06_analysis/formal-v1/results.md`,
`fisher-z-ready-effects.csv`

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

**Objectives.** To systematically review, cross-domain with health communication as a prespecified subgroup, how accurately LLM-simulated/predicted responses match human-observed responses to the same persuasive messages or experimental manipulations, and to compare simulation types (persona simulation vs calibrated prediction) narratively.

**Methods (formal-v1, provisional).** Empirical validation studies comparing
LLM persona simulation, silicon sampling, synthetic respondents, LLM agents
or calibrated LLM prediction against human responses to the same
messages/manipulations, reporting extractable accuracy, in English or Chinese
with no date limit, were eligible; calibrated prediction was coded separately
from persona simulation throughout. The formal-v1 full-text segment comprised
61 reports from the formal database search and 28 from supplementary
searching. Full-text screening and extraction were single-pass machine (AI)
procedures with source locators, pending human calibration and verification.
Pearson correlations with an identifiable paired-unit denominator were
designated Fisher-z-ready; pooling was prespecified with at least three independent studies. That threshold was met (6 effects, 3 studies), but pooling was not performed as a formal deviation from the prespecified rule because the three studies occupy different simulation-type/domain strata (calibrated/health, persona/non-health, persona/social-science) and τ² estimation is unreliable at k=3; synthesis is therefore narrative, reported following the SWiM (Synthesis Without Meta-analysis) guideline (Campbell et al., BMJ 2020).

**Results (formal-v1, provisional).** Of 89 reports sought for retrieval, 13
were not retrieved (1 supplementary-only Cui published version awaiting main text and 12
preprint-only reports without a legal open-access copy found), 76 were
assessed for eligibility, 40 were excluded and **36 studies were included**.
The commonest exclusion reason was no persuasion or experimental-effect
outcome (n=24), followed by not an empirical primary study (n=7), no human
comparator (n=5), different stimuli (n=2) and LLM-as-persuader (n=2).
Included studies used agent simulation (n=15), persona simulation (n=13),
calibrated prediction (n=5), silicon sampling (n=2) or an unclear/direct
prediction design (n=1); only **3 addressed health communication**.
Extraction yielded 102 effect rows. Only **6 effects from 3 studies** were
Fisher-z-ready: Sheeran et al. 2024 (calibrated, health; *r*=0.84 across 38
text messages and *r*=0.53 text-only / 0.83 text-plus-image across 202
advertisements, the latter pair dependent), Wang & Zhu (persona,
non-health; *r*=0.803 and 0.875 across 9 scenario cells each, dependent, with
alignment partly built in by directional calibration rules) and Ashokkumar
et al. 2026 (persona, social-science experiments; *r*=0.85 across 469
treatment effects from 70 experiments). Although k=3 meets the prespecified
pooling threshold, **no pooled correlation, subgroup test or moderator test
is reported, as a formal deviation from the prespecified rule**: the three
studies fall in different strata (calibrated/health, persona/non-health,
persona/social-science), so a pooled mean would average across the very
contrasts the review was designed to separate, and τ² cannot be estimated
reliably at k=3. Accuracy in the 36 studies was predominantly reported as
replication/direction rates and both-arm effect sizes rather than
correlations: main-effect replication ranged from 0% under a standard
silicon-sampling prompt in consumer research to approximately 73–76% in
large-scale experimental replications, whereas interaction effects replicated
far less often (27–46%). Where both-arm effects were reported, simulated
effects typically matched human effects in direction but exaggerated their
magnitude (in one polarized-discourse study, *d*=6.34 simulated vs 1.27
human, approximately fivefold), with outright direction reversals in a
minority of studies.

**Conclusions (formal-v1, provisional).** This systematic review with narrative synthesis does not report a pooled estimate: only 3 studies reported Fisher-z-ready correlations, in three different simulation-type/domain strata (formal deviation from the prespecified pooling rule, §2.7), and accuracy metrics were heterogeneous across the 36 included studies. The evidence does not support a pooled estimate of LLM persona-simulation accuracy, calibrated-
prediction accuracy or health-communication accuracy: each contrast rests on
a single Fisher-z-ready study, and health evidence comprises only three
included studies. The defensible headline is qualitative — direction is
often replicated, magnitude is often exaggerated, and interaction effects
replicate poorly. Retrieval of the 13 missing reports, human calibration and
verification, completion of the remaining searches, registration, and a
prespecified synthesis for non-correlation accuracy metrics are prerequisites
for any quantitative claim.

**Keywords:** large language model; persona simulation; silicon sampling;
synthetic respondents; calibrated prediction; perceived message effectiveness;
health communication; systematic review; narrative synthesis; SWiM; PRISMA 2020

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
responses of adults aged 20 years and over in Taiwan to heated-tobacco
health messages — although it does not itself test persona role-play. Elsewhere,
validation studies report a wide spread of accuracy: near-perfect
correlations for some rating tasks, modest average correlations across many
outcomes, and marked accuracy gaps for demographic and political subgroups.
Single-study headlines therefore cannot answer the practical question: *how
accurately, on average and in a new setting, does LLM simulation predict
human responses — and does the answer differ for persona simulation versus
calibrated prediction, and for health communication versus other domains?*

A cross-domain systematic review with narrative synthesis, with health
communication as a prespecified subgroup, is needed because (i) health-specific validation studies are few,
so health conclusions must borrow strength transparently rather than by
analogy; (ii) method (persona vs calibrated), domain, outcome type and
population subgroup are plausible effect modifiers that single studies cannot
disentangle; and (iii) correlation alone is an incomplete accuracy metric —
calibration slope, mean bias, effect-size overestimation and subgroup gaps
determine whether simulated rankings can be trusted for decisions.

### 1.2 Objectives

This review as conducted (formal-v1) is a systematic review with narrative
synthesis (SWiM); it does not estimate a pooled average correlation. Its
objectives are:

1. Describe, cross-domain, how accurately LLM-simulated/predicted responses
   match human-observed responses to the same persuasive messages or
   experimental manipulations, as reported in validation studies.
2. Compare accuracy narratively by simulation type (persona simulation vs
   calibrated prediction vs agent simulation vs silicon sampling) and for
   the prespecified health-communication subgroup versus other domains,
   without subgroup or moderator significance testing.
3. Summarise secondary accuracy dimensions: rank correlation, direction
   agreement, calibration slope/intercept, mean bias, simulated-to-human
   effect-size ratio (magnitude overestimation), and within-study subgroup
   accuracy gaps.
4. Identify design features associated with accuracy (persona richness,
   calibration seeding, model family/generation, outcome type, human sample)
   to inform validation design for applied message pretesting.

Pooling of Fisher-z correlations was prespecified in the protocol if at
least three independent studies reported them; that threshold was met
(6 effects, 3 studies) but pooling was not performed, as a formal deviation
for the reasons given in §2.7. This draft reports objectives 1–4 narratively
from the 102 extracted effect rows.

## 2. Methods

Methods below describe the planned formal review (protocol and analysis plan
v0.1, 20 December 2026) and, in each subsection, what was actually done in
formal-v1. Deviations from the planned human dual procedures are stated
explicitly and are not relabelled as equivalent.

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
issue in screening (E4 was the commonest full-text exclusion, n=24; see
§3.1) and remains subject to the outstanding human calibration check.

### 2.2 Information sources and search strategy

Planned sources: PubMed, Scopus, Embase, PsycINFO, Web of Science, ACM
Digital Library, arXiv/medRxiv/SocArXiv/OSF preprints, and backward citation
searching of silicon-sampling systematic reviews. Core concept structure:
(LLM OR GPT OR "large language model") AND (persona OR "silicon sampling" OR
"synthetic respondent*" OR "simulated participant*" OR agent*) AND
(predict* OR mimic* OR replicat* OR validat*) AND (persuas* OR message* OR
experiment* OR "health communication"). No randomised-trial filter
(validation-study designs).

**Formal-v1 execution (20 December 2026).** The full-text segment combined
61 reports from the formal database search (manual institutional exports
merged with API-accessible sources) and 28 additional reports from
supplementary searching, with no DOI/title overlap between the two sets
(89 sought in total). Scopus API access from the assistant environment
returned 403 (entitlement insufficient); this did not preclude institutional
web searching/export by the review lead. ACM Digital Library was not
searched (no authorisation), and an OpenAlex/DBLP supplementary rerun is
still pending after quota/bot-check failures; backward-citation and
supplementary searching therefore remain incomplete. Search counts and the
full PRISMA flow upstream of the full-text segment must be reconciled and
human-checked before any total is reported as final.

### 2.3 Selection process

Planned: independent dual human title/abstract and full-text screening with
adjudication, after calibration on the E4 borderline.

**Formal-v1 execution:** full-text screening was a **single machine (AI)
pass in 8 parallel batches**, covering 66 local-PDF full texts (including institutionally supplied PDFs
verified by first-page title), 5 open-access HTML full texts and 5
record-type/abstract judgements (76 assessed); 13 reports were not retrieved. All 89 record IDs were accounted for exactly once. This is **not**
independent dual human screening and not person+machine dual screening, and
no inter-rater reliability statistic is claimed for it. The review lead's
calibration check (50 title/abstract excludes plus include/maybe
verification) is outstanding and may change counts.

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

**Formal-v1 execution:** single-pass machine extraction with mandatory
locators (PDF page/table/figure or HTML section) into
`05_extraction/formal-v1/extraction.csv`: **102 effect rows from the 36
included studies** (headline plus distinct secondary effects; not every model
variant). Not-reported values were coded NR and no paired-unit *n* was
inferred. This is **not dual extraction**; human verification of numeric
values is still required. Dependency flags were recorded (e.g. a preprint and
its likely published version counted once; studies sharing one human
benchmark; dependent effect pairs within Sheeran and within Wang & Zhu).

### 2.5 Risk-of-bias assessment

A pilot adapted QUADAS-like tool (`05_extraction/rob-form.md`) rates six
domains — D1 human benchmark, D2 model/version reporting, D3 prompt/persona
(including calibration leakage: seed items must be excluded from evaluation),
D4 sampling/runs, D5 outcome/analysis (including selective/maximum reporting),
D6 flow/timing — as Low / Some concerns / High, with a separate applicability
judgement for the health-communication question. No summary score is computed.
Planned formal assessment is independent dual human assessment with support
quotes from full text. **Formal-v1 execution:** all 36 included studies were
assessed in a **single machine (AI) first pass** (3 batches, support paraphrase
+ locator per domain in `05_extraction/formal-v1/rob-assessments.csv`),
**pending human verification** — not dual human assessment. Earlier pilot
judgements are superseded.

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

**Formal-v1 execution and formal deviation from the prespecified pooling
rule.** Six effects from 3 studies met the Fisher-z-ready definition
(Pearson *r* plus paired-unit *n*): Sheeran et al. 2024 (calibrated
prediction, health communication; 3 effects, one dependent pair), Wang &
Zhu (persona simulation, non-health public service; 2 dependent effects)
and Ashokkumar et al. 2026 (persona simulation, social-science experiments;
1 effect, *r*=0.85, n=469 effects). The prespecified threshold of at least
three independent studies was therefore met. **Pooling was nevertheless not
performed. This is a formal deviation from the prespecified analysis plan,
recorded here rather than silently applied**, for two reasons: (i) the three
studies fall in different prespecified strata — calibrated/health,
persona/non-health and persona/social-science — so a single pooled mean
would average across the simulation-type and domain contrasts the review was
designed to separate, and no stratum contains more than one study, so no
within-stratum pool, subgroup difference or moderator test is possible; and
(ii) at k=3, between-study variance (τ²) estimation by REML or
DerSimonian–Laird is unreliable and Hartung–Knapp intervals and prediction
intervals would be uninformatively wide/unstable, so a pooled *r* would
convey false precision. Accordingly **no random-effects model was fitted and
no pooled *r*, subgroup difference or moderator effect is reported**
(`06_analysis/formal-v1/results.md`); the six effects are reported
individually (§3.4) and synthesis is narrative under SWiM. The remaining 96
extracted rows report accuracy as replication/direction rates, both-arm
effect sizes, error/distributional metrics, chance-corrected agreement,
Spearman correlations without a numeric value, Pearson *r* without
paired-unit *n*, or psychometric reliability correlations that must not be
pooled with experimental-effect accuracy; these are synthesised narratively.
Pilot pooled estimates were not mixed into formal-v1. Any future pooling
requires retrieval of the 13 missing reports, author clarification of
paired-unit denominators, enough Fisher-z-ready studies within strata to
estimate τ² credibly, and a prespecified approach for non-correlation
accuracy metrics; if pooling is later performed it must be reported as a
further dated amendment, not as the original prespecified analysis.

#### Synthesis without meta-analysis (SWiM) reporting

Because no pooled estimate is reported, synthesis and its reporting follow
the SWiM guideline (Campbell M et al. Synthesis without meta-analysis
(SWiM) in systematic reviews: reporting guideline. *BMJ* 2020;368:l6890).
Compliance with the nine SWiM items in formal-v1 is as follows.

| SWiM item | How addressed in this review |
|---|---|
| 1. Grouping studies for synthesis | Studies/effects grouped prespecified by simulation type (persona simulation vs calibrated prediction vs agent simulation vs silicon sampling) and domain (health communication vs other); secondarily by accuracy metric type (correlation, replication/direction rate, both-arm effect size, agreement/error metrics; Table 2). Grouping rationale: simulation type and domain are the hypothesised effect modifiers; metric type determines comparability. |
| 2. Standardised metric and transformation | Pearson *r* with paired-unit *n* was the prespecified standardised metric, Fisher-z transformed for any pooling. No transformation was applied to non-correlation metrics: replication rates, both-arm *d*/mean differences and agreement statistics are reported in their original units and were not converted to *r*, because conversion assumptions (e.g. from *d* or direction agreement) are not validated for prediction-accuracy data. Spearman correlations were kept separate from Pearson *r*. |
| 3. Synthesis method | Narrative synthesis structured by the groups in item 1: within each metric group, effects are tabulated (Table 1, Table 2, Figure 2), ranges and patterns described, and direction/magnitude agreement with the human benchmark summarised qualitatively. No vote counting based solely on statistical significance was used; direction-of-effect summaries are accompanied by magnitude information where reported. |
| 4. Criteria for prioritising results | Headline effects were prioritised prespecified: Fisher-z-ready correlations first, then large-scale replication programmes, then both-arm effect-size comparisons. Best-model/best-prompt/best-cell results reported by primary studies were flagged as selective-reporting signals rather than prioritised. Health-communication studies were prioritised for the prespecified subgroup regardless of metric type. |
| 5. Investigation of heterogeneity | Heterogeneity was investigated narratively across simulation type, domain, outcome type, modality (e.g. text-only vs text-plus-image), model family/generation and persona richness/calibration seeding. No subgroup difference or moderator test is reported, because each Fisher-z-ready stratum contains a single study; heterogeneity findings are therefore descriptive (e.g. main-effect replication 0-76%, interaction replication 27-46%). |
| 6. Certainty of evidence | No formal certainty rating is assigned in formal-v1 (see \u00a72.8). Any applied claim would be very low certainty owing to machine screening/extraction pending human verification, 13 unretrieved reports, incomplete searching, deferred registration, sparse health evidence (3/36 studies) and absence of a pooled estimate. A formal adapted GRADE-like assessment per SWiM item 6 is required before submission. |
| 7. Data presentation methods | PRISMA 2020 flow diagram (Figure 1), study characteristics table (Table 1), effect-metric summary table (Table 2) and replication-rate figure (Figure 2). Individual Fisher-z-ready effects are tabulated with paired-unit denominators (\u00a73.4); no forest plot is presented because no pooling was performed. |
| 8. Reporting results | Results are reported by synthesis group with effect ranges, direction and magnitude patterns, and explicit statement that no pooled correlation, subgroup test or moderator test is reported (\u00a73.5). Dependent effects within studies are identified and not treated as independent. |
| 9. Limitations of the synthesis | Narrative synthesis cannot estimate average accuracy or test subgroup differences; metric heterogeneity, selective reporting of correlations (3/36 studies), dependent effects and sparse health evidence limit comparability. These limitations are stated in \u00a74.4 and preclude quantitative claims beyond triage-level interpretation. |


### 2.8 Certainty of evidence

GRADE is not directly validated for prediction-accuracy systematic reviews. If a
certainty summary is presented in the formal review it will be labelled an
adapted GRADE-like judgement (risk of bias, inconsistency via prediction
interval width, indirectness/applicability, imprecision, reporting bias) with
rationale per domain. No certainty rating is assigned in formal-v1; machine
screening/extraction without human verification, 13 unretrieved reports,
incomplete searching, deferred registration and the absence of any pooled
estimate would plainly place any applied claim at very low certainty.

### 2.9 Registration and protocol

Registration is **deferred** by decision of the review lead
(20 December 2026). OSF Registries is the recommended registry for this
cross-domain methods question; PROSPERO would be appropriate only if scope
were narrowed to health outcomes. The protocol/analysis plan (v0.1) should be
locked and registered before the review is treated as final, with a
competitor scan re-run
immediately beforehand given the speed of the field. Any post-registration
change will be a dated deviation, not a silent edit.

## 3. Results (formal-v1, provisional)

### 3.1 Study selection

PRISMA full-text segment (machine-screened; **provisional, not final**):

| Stage | n |
|---|---:|
| Reports sought for retrieval | 89 (61 formal-v1 + 28 supplementary) |
| Reports not retrieved | 13 (1 supplementary-only + 12 no legal open-access copy found) |
| Reports assessed for eligibility | 76 (71 full text + 5 record-type/abstract) |
| Reports excluded | 40 |
| **Studies included** | **36** (24 formal-v1 + 12 supplementary) |

![PRISMA 2020 flow diagram (formal-v1, provisional)](figures/prisma-2020-flow.svg)

**Figure 1.** PRISMA 2020 flow diagram (formal-v1, provisional,
machine-screened; 20 December 2026). Formal database records: Embase
188, Scopus 2,732, Web of Science 705 and PsycINFO 18 (3,643 manual
exports), deduplicated to 2,836, plus 21 PubMed-only records = 2,857
screened, 2,796 excluded at title/abstract, 61 sought. Supplementary
searching/backward citation contributed 2,864 new records screened,
2,836 excluded and 28 sought. Combined: 5,721 screened, 89 sought, 13
not retrieved, 76 assessed, 40 excluded (E4 24, E5 7, E2 5, E3 2, E1 2)
and 36 included. Counts are provisional pending human calibration,
retrieval of the 13 missing reports, ACM Digital Library searching and
the OpenAlex/DBLP supplementary rerun. PNG and PDF versions:
`figures/prisma-2020-flow.png`, `figures/prisma-2020-flow.pdf`.

Exclusions by code: E4 no persuasion/experimental-effect outcome 24; E5 not
an empirical primary study 7 (including the *Adaptive Instructional Systems*
proceedings chapter, VirTLab, DOI 10.1007/978-3-031-92970-0_20, excluded as a
conference-proceedings/handbook item per the review lead's direction); E2 no
human comparator 5; E3 different stimuli 2; E1 LLM-as-persuader 2; E8
language 0. The NEJM AI report on cognitive biases in synthetic clinician
respondents (DOI 10.1056/AIcs2400639), available only as an abstract, was
excluded under E4: cognitive-bias differences are not message-persuasion or
experimental-effect prediction accuracy. The 13 unretrieved reports comprise 1 supplementary-only published version
(Cui et al., main text not retrieved; supplementary information only, with
the corresponding preprint included and counted once) and 12 mostly
preprint-only reports without a legal open-access copy found; several look
potentially eligible from their abstracts. No paywall bypass was attempted. Upstream
PRISMA counts (records identified/screened at title/abstract) remain subject
to reconciliation, the outstanding human calibration check, the pending
OpenAlex/DBLP rerun and the unsearched ACM Digital Library, and are therefore
not finalised here.

### 3.2 Study characteristics

The 36 included studies comprised agent simulation (n=15), persona simulation
(n=13), calibrated prediction seeded with human ratings (n=5), silicon
sampling (n=2) and one unclear/direct outcome-prediction design. Only three
addressed health communication: Sheeran et al. 2024 (vaping-prevention
messages, calibrated), Das et al. (COVID-19 public-messaging conjoint,
persona) and Wadi & Ma (choice-trained models including vaccine/food-label
datasets, calibrated). Extraction produced 102 effect rows with locators;
every included study contributed at least one row. Full characteristics
(model/version, persona richness, prompts, human samples) are in
`05_extraction/formal-v1/extraction.csv` and require human verification
before tabulation in a final report.

**Table 1.** Characteristics of the 36 included studies (formal-v1, provisional, machine-extracted; human verification pending).

| ID | Study | Year | Domain | Health | Simulation type | LLM model(s) | Human N | Effect rows | Fisher-z ready |
|---|---|---:|---|---|---|---|---:|---:|---|
| M1817 | Alekseenko et al. 2025 | 2025 | economics | no | agent_simulation | All 5 models (GPT-4o illustrative); Claude Sonnet 4 (illustrative); 5 models; GPT-4o / GPT-4o mini (closest); GPT-4o min | NR | 4 | no |
| SUPP0020 | Chen et al. 2025 | 2025 | economics | no | unclear | gpt-4o-2024-11-20 (CoT prompt, 20 repeats); gpt-4o-2024-11-20 (basic prompt, 20 repeats) | NR | 2 | no |
| M0996 | Cherep et al. 2026 (default nudge) | 2026 | economics | no | agent_simulation | Multiple (GPT-3.5 Turbo to GPT-5; Claude 3 Haiku to 4.5 Sonnet; Gemini 1.5/2.5; o3/o3 Mini); Multiple (see default row) | NR | 3 | no |
| M2675 | Filippas et al. dictator-game replication (Charness & Rabin) | 2024 | economics | no | persona_simulation | GPT-3.5-turbo and GPT-4-1106-preview; GPT-4-1106-preview; GPT-4-1106-preview (AI employers) | NR | 4 | no |
| M1689 | Han et al. | 2025 | economics | NR | agent_simulation | GPT-3.5; GPT-4 | NR | 2 | no |
| SUPP0016 | Polachek et al. PD stake effect (ChatGPT-3.5-turbo) | 2024 | economics | no | persona_simulation | ChatGPT-3.5-turbo; ChatGPT-4.0; Gemini 1.0 Pro | 162 | 3 | no |
| M1798 | Sreedhar et al. PGG game-name priming | 2025 | economics | no | agent_simulation | GPT-4o-mini multi-agent | 100 | 3 | no |
| M1987 | Das et al. 2025 (COVID-19 conjoint, Spearman) | 2025 | health_communication | yes | persona_simulation | GPT-3.5 and GPT-4 (Methods); figures labelled GPT-4o and cost analysis GPT-4 Turbo — model labelling inconsistent in source, coded as reported | 2040 | 2 | no |
| SUPP0002 | Sheeran et al. 2024 Study 1 (text-only) | 2024 | health_communication | yes | calibrated_prediction | GPT-4.0 | 656 | 3 | yes |
| M1639 | Bickley et al. | 2025 | marketing | no | agent_simulation | gpt-3.5-turbo (SurveyLM) | NR | 6 | no |
| SUPP0022 | Chen et al. | 2024 | marketing | NR | unclear | GPT-4-turbo-2024-04-09 | NR | 4 | no |
| M0992 | Lu et al. | 2026 | marketing | NR | agent_simulation | Claude 3.5 Sonnet | 2000000 | 1 | no |
| M0885 | Ozpinar & Ozpinar 2026 | 2026 | marketing | no | persona_simulation | Claude Sonnet 4 (claude-sonnet-4-20250514) | 54 | 2 | no |
| M1952 | Shapira et al. | 2025 | marketing | NR | agent_simulation | Text-Bison (language-based heuristic review scoring) within heuristic-mixture simulated DM; Text-Bison language-based he | 245 | 3 | no |
| SUPP0025 | Wadi & Ma unseen-study part-worth recovery (headline) | 2026 | health_communication | yes | calibrated_prediction | Choice-trained KEV + empirical-Bayes shrinkage with human pilot; KEV decision models 0.8B/4B/9B choice-trained on 2 stud | NR | 3 | no |
| PUB018 | Yeykelis et al. main effects | 2024 | marketing | no | persona_simulation | Claude 3.5 Sonnet (claude-3-5-sonnet-20240620), temp 0.7 | 19447 | 3 | no |
| M2009 | Yoo et al. silicon-sample replication (standard prompt) | 2025 | marketing | no | silicon_sampling | ChatGPT-4 (GPT-4) | NR | 2 | no |
| M1123 | Zhang et al. 2026 (AEM) | 2026 | marketing | no | calibrated_prediction | Claude Sonnet 3.5v2 (pre-trained) + bias-correction model; Qwen3-4B tuned variant; LLM personas (model NR for regional t | NR | 3 | no |
| M2184 | Xuan et al. | 2025 | other:HCI | NR | agent_simulation | GPT-4o (primary) | 268 | 3 | no |
| M0061 | Unal Eyi & Zhuang | 2026 | other:attacker_defender_signaling | no | agent_simulation | GPT-4o (gpt-4o-2024-05-13) | 975 | 2 | no |
| M1845 | Doudkin et al. 2025 | 2025 | other:environmental_communication | no | persona_simulation |  | 1129 | 3 | no |
| M2038 | Wang & Zhu scenario-mean alignment (AI service trust) | 2026 | other:public_service | no | persona_simulation | Claude Opus 4.6 (claude-opus-4-6) | 182 | 2 | yes |
| M0949 | Donkers & Ziegler | 2026 | other:social_media_discourse | no | calibrated_prediction | DeepSeek Chat | 122 | 4 | no |
| SUPP0019 | Bojic et al. | 2026 | other:social_media_reactions | no | persona_simulation | 27 LLMs pooled (best x-ai/grok-3-mini-fast); 27 LLMs pooled, persona-specificity contrast; GPT-5.2 (openai/gpt-5.2-chat- | 1511 | 4 | no |
| SUPP0015 | Kolluri et al. unseen studies distribution alignment | 2025 | other:social_science_experiments | no | calibrated_prediction | LLaMA3-8B SFT + reasoning; Socrates-Qwen2.5-14B (SFT finetuned); GPT-4o comparator; Socrates-Qwen2.5-14B (contrastive DP | NR | 3 | no |
| M0370 | Chen et al. | 2026 | politics | no | persona_simulation | GPT-5.1; Qwen-Max | 1407 | 4 | no |
| M0828 | Donkers & Ziegler 2026 | 2026 | politics | no | persona_simulation | DeepSeek-V3 (primary); DeepSeek-V3 (primary); GPT-5-mini and Gemini-3-Flash-Preview replications | 122 | 4 | no |
| PUB019 | Wali & Tayyab outgroup belief shift (GPT-5.1 headline) | 2026 | politics | no | silicon_sampling | GPT-5.1; Gemini 2.0 Flash | 526 | 3 | no |
| SUPP0005 | Aher et al. 2023 | 2023 | psychology | no | persona_simulation | LM-5 (text-davinci-002); LM-5 (text-davinci-002) for first three TEs | 40 | 2 | no |
| SUPP0009 | Cui et al. 2024 preprint (GPT-4 main effects) | 2024 | psychology | no | agent_simulation | GPT-4 (Claude/DeepSeek in notes); GPT-4 (headline; Claude 3.5 Sonnet and DeepSeek V3 in notes) | NR | 3 | no |
| M1236 | M1236 algorithm aversion | 2026 | psychology | NR | agent_simulation | GPT-3.5 and GPT-4; GPT-4 | NR | 3 | no |
| M0764 | Pilli & Nallur individual prediction (headline) | 2026 | psychology | no | agent_simulation | GPT-4.1; GPT-4.1 (HL2 human-likeness prompt) | 1100 | 4 | no |
| M0720 | Rieger & Roesler Exp1 (Logg replication) | 2026 | psychology | no | agent_simulation | ChatGPT agent mode (GPT 5.1) | 202 | 2 | no |
| SUPP0003 | Ashokkumar et al. 2026 Nature | 2026 | social_science_experiments | no | persona_simulation | GPT-4 | 119330 | 1 | yes |
| SUPP0026 | Xiong et al. 2025 tourism | 2025 | tourism_marketing | no | persona_simulation | GPT-3.5-turbo | NR | 1 | no |
| SUPP0004 | Zhang et al. 2026 operations | 2026 | operations_management | no | agent_simulation | multiple LLMs | NR | 1 | no |

NR = not reported in extraction. Health flag as coded in extraction; only 3 studies were health communication (Sheeran, Das, Wadi & Ma).

### 3.3 Risk of bias

All 36 included studies were assessed with the adapted QUADAS-like tool
(§2.5) in a single machine first pass, **pending human verification**
(`05_extraction/rob-table.md`; per-domain support locators in
`05_extraction/formal-v1/rob-assessments.csv`). Overall: **Low risk 0,
Some concerns 12, High risk 24**. By domain (Low / Some / High): D1 human
benchmark 4/16/16, D2 model/version 2/30/4, D3 prompt/persona 0/31/5,
D4 sampling/runs 0/35/1, D5 outcome/analysis 3/24/9, D6 flow/timing 6/26/4.
No study was Low risk overall. The commonest High-risk driver was D1:
published human benchmarks that may be in model training data, without
held-out/novel stimuli or contamination discussion. D2–D4 were dominated by
Some concerns from unreported model snapshot/temperature, prompt verbatim/
preregistration, and run-to-run variability/refusals — reporting gaps, not
demonstrated bias. D5 High risk reflected selective/best-cell reporting and
correlations without paired-unit *n* or confidence intervals. Applicability
for the health-communication question was Low concern for the 3 health
studies and High concern for the 33 non-health studies (applicability, not
quality). Because assessment is machine-only and unverified, no
risk-of-bias sensitivity analysis is reported; dual human verification is
required before these judgements are treated as final.

![Figure 3 RoB traffic light](figures/figure3-rob-traffic-light.svg)

**Figure 3.** Risk-of-bias traffic-light plot, 36 included studies
(adapted QUADAS-like D1–D6 + overall; machine assessment pending human
verification). PNG/PDF: `figures/figure3-rob-traffic-light.png`,
`figures/figure3-rob-traffic-light.pdf`.

### 3.4 Individual study results (Fisher-z-ready effects)

| Study | Domain / method | Effect | *r* | Paired units (*n*) |
|---|---|---|---:|---:|
| Sheeran et al. 2024 | Health / calibrated | Text messages | 0.84 | 38 messages |
| Sheeran et al. 2024 | Health / calibrated | Advertisements, text-only input | 0.53 | 202 ads |
| Sheeran et al. 2024 | Health / calibrated | Advertisements, text-plus-image input | 0.83 | 202 ads (dependent with text-only) |
| Wang & Zhu | Non-health (public service) / persona | Scenario-mean alignment, trust | 0.803 | 9 scenario cells |
| Wang & Zhu | Non-health (public service) / persona | Scenario-mean alignment, intention | 0.875 | 9 scenario cells (dependent) |
| Ashokkumar et al. 2026 | Non-health (social science) / persona | Treatment-effect prediction, 70 experiments | 0.85 | 469 effects |

Where Pearson *r* with paired-unit *n* is reported at all (3/36 studies), it
is high but imprecise and design-dependent: Sheeran's accuracy depended on
calibration seeding and on image input (*r*=0.53 vs 0.83 for the same
advertisements), and Wang & Zhu's alignment was partly built in by
directional calibration rules over only nine cells. Other extracted
correlations were not Fisher-z-ready because paired-unit *n* was not reported
or the correlation indexed psychometric reliability rather than
experimental-effect accuracy.

### 3.5 Synthesis results — no pooled estimate

**No pooled correlation is reported (formal deviation, §2.7).** Six
Fisher-z-ready effects from 3 studies meet the prespecified k≥3 threshold,
but they occupy three different strata (calibrated/health, persona/
non-health, persona/social-science), with dependent effect pairs in two
studies; no stratum contains more than one study, and τ² and Hartung–Knapp
intervals at k=3 would be unreliable in any informative sense. The
prespecified persona-vs-calibrated and health-vs-other contrasts therefore
cannot be tested. Reporting a pooled *r* under these conditions would be
false precision; the earlier pilot pool is superseded and must not be cited.

The modal accuracy evidence across the 36 studies is instead
replication/direction rates and both-arm effect sizes, and it is consistent:
**direction is often replicated, magnitude is often exaggerated, and
interaction effects replicate poorly.** Main-effect replication ranged from
0% under a standard silicon-sampling prompt in consumer research to 72.7%
(156 experiments, GPT-4) and 76% (84/111) in large-scale experimental
replications; interaction-effect replication was 45.7% and 27% in those same
programmes. Both-arm comparisons repeatedly showed simulated effects larger
than human effects (e.g. uncertainty *d*=6.34 simulated vs 1.27 human;
intention differences of 0.11–0.19 simulated vs ≈0.007 human; mean Fisher
*z* 0.515 simulated vs 0.266 human), with outright direction reversals in a
minority of studies. Health evidence beyond Sheeran was non-correlational:
a COVID-19 messaging conjoint reported a qualitatively very strong Spearman
association without a numeric coefficient, and choice-trained models reduced
part-worth error by 12–99% across datasets without reporting *r*.

**Table 2.** Summary of 102 extracted effect rows by accuracy metric type (formal-v1, provisional).

| Metric type | Effect rows | Studies contributing* | Interpretation |
|---|---:|---|---|
| Both-arm effect sizes (d, h, pp, mean difference) | 43 | most studies | Direction often replicated, magnitude often exaggerated |
| Direction agreement | 14 | — | Sign match without magnitude calibration |
| Pearson r (paired units) | 12 | 3 Fisher-z-ready studies (Sheeran, Wang & Zhu, Ashokkumar) | Only 6 effects / 3 studies Fisher-z-ready; no pooling (formal deviation, §2.7) |
| Replication / conclusion accuracy | 9 | Cui, Yeykelis, Yoo et al. | Main effects 0–76%, interactions 27–46% |
| Classification accuracy / kappa / MCC | 7 | — | Task-specific, not comparable across studies |
| Rank / similarity (Spearman, cosine) | 6 | incl. Das COVID-19 conjoint | Qualitative strong association, no numeric r for health |
| Other (MAE, %, qualitative) | 11 | — | Heterogeneous, narrative synthesis only |
| **Total** | **102** | **36 studies** | |

*Metric coding from extraction.csv accuracy_metric field, grouped for summary; rows are dependent within studies.

![Figure 2 replication rates](figures/figure2-replication-rates.svg)

**Figure 2.** Replication rates in large-scale LLM simulation programmes (formal-v1, provisional). Main-effect replication 72.7–76% in Cui/Yeykelis programmes but 0% under a standard silicon-sampling prompt (Yoo); interaction-effect replication 27–45.7%. PNG/PDF: `figures/figure2-replication-rates.png`, `figures/figure2-replication-rates.pdf`.

### 3.6 Sensitivity and influence analyses

Not applicable: with no pooled estimate, leave-one-out, subgroup and
moderator analyses would be uninterpretable. The decisive sensitivity is
structural — excluding calibrated prediction leaves two persona studies in
different domains (Wang & Zhu, non-health, nine cells; Ashokkumar et al.,
social-science experiments); restricting to health leaves one calibrated
study (Sheeran). No stratum can be pooled.

### 3.7 Reporting biases

Not assessable quantitatively (no pool; k<10 Fisher-z-ready studies). The
larger suspected bias is within-study selective reporting and
selection-into-poolability: only 3 of 36 studies report Pearson *r* with a
paired-unit denominator, and those correlations are high, whereas the wider
extracted evidence (replication rates, both-arm magnitudes, reversals) is
substantially less favourable. A synthesis pooling only conveniently
reported correlations would overstate accuracy.

### 3.8 Certainty of evidence

Not rated (see §2.8). Machine screening/extraction pending human
verification, 13 unretrieved reports, incomplete searching (ACM unsearched;
OpenAlex/DBLP rerun pending), deferred registration, three health studies
and the absence of any pooled estimate would place any applied claim at very
low certainty.

## 4. Discussion

### 4.1 Summary of formal-v1 evidence

Formal-v1 replaced the pilot's convenience set with 36 included studies and
102 extracted effect rows — and, in doing so, removed the basis for the
pilot's headline pooled correlations. Only three studies report Fisher-z-ready
correlations — one calibrated/health (Sheeran), one persona/non-health
(Wang & Zhu, nine scenario cells, alignment partly built in) and one
persona/social-science (Ashokkumar et al. 2026, *r*=0.85 across 469 effects)
— in three different strata, so, by formal deviation from the prespecified
pooling rule (§2.7), no pooled, subgroup or moderator estimate is reported. What the 36 studies do show,
consistently, is a pattern: simulated effects usually point in the human
direction, frequently exaggerate human magnitudes (up to approximately
fivefold in one both-arm comparison), and replicate interaction effects far
less often (27–46%) than main effects (up to 73–76% in the largest
programmes, 0% under a standard consumer silicon-sampling prompt). Health
communication remains thin (3/36 studies) and, for correlation accuracy,
rests on a single calibrated study whose accuracy fell from *r*=0.83–0.84 to
0.53 when advertisements were presented text-only. Accuracy in this
literature is a property of a method × domain × modality × subgroup
combination, not of "LLM simulation" in general.

### 4.2 Interpretation in context

Three patterns qualify any optimism from high individual correlations.
First, **correlation-reporting studies are a selected minority**: 33 of 36
included studies report accuracy in other metrics, and those metrics
(replication rates, both-arm magnitudes, occasional reversals) are less
favourable than *r*≈0.8 headlines. Second, **direction is not magnitude**:
simulated effects that replicate sign while inflating size severalfold may
support ranking/triage but cannot estimate population effects, and
interaction effects — often the quantities message designers actually need
(which message works for whom) — replicate worst. Third, **calibrated
prediction is not persona simulation**: the only health correlation evidence
comes from seeding a model with human ratings and predicting held-out items,
whereas persona/agent studies dominate the included set (28/36: agent 15, persona 13) without
contributing poolable health correlations. Conflating the two methods
overstates what persona role-play has demonstrated for health-message
pretesting.

### 4.3 Implications for heated-tobacco message pretesting

The motivating application — using LLM simulation to anticipate responses of
adults aged 20 years and over in Taiwan to heated-tobacco health messages —
should be designed around what formal-v1 actually shows:

1. **Do not cite Sheeran *r* = 0.84 as persona-simulation evidence.** It is
   calibrated (few-shot) prediction: GPT-4 seeded with a few human PME
   ratings, with seed items excluded from evaluation. The primary analysis
   of any heated-tobacco validation should therefore be calibrated/few-shot
   prediction — collect human PME ratings for a seed subset of messages,
   predict held-out messages, and report accuracy on the held-out set —
   with unseeded persona simulation as an exploratory comparator only.
   Health-domain persona-simulation correlation evidence in this review is
   zero studies.
2. **Human validation is the study, not an optional check.** Given health
   correlation evidence k = 1 (calibrated) and persona health PME k = 0 in
   the Fisher-z-ready formal-v1 set, any Taiwan heated-tobacco application
   in adults aged 20 years and over is itself a validation study requiring
   a human PME benchmark, prespecified accuracy thresholds, and
   calibration/bias reporting — including the simulated-to-human effect-size
   ratio and mean bias, not correlation alone — before simulated rankings
   inform message selection. Simulated respondents must not replace human
   pretesting.
3. **Prespecify modality and subgroup analyses.** The Sheeran text-only
   drop (*r* = 0.53) warns that text-only simulation of multimodal messages
   (packaging, social-media creative, video) may fail; accuracy must be
   estimated in Chinese-language messages in the target adult population,
   given the subgroup gaps seen in other domains. Subgroup (interaction)
   accuracy — for example by education — is the hardest quantity to
   replicate (interaction replication 27–46% in this review) and should be
   prespecified as exploratory.
4. **Use simulation for triage, with decision rules stated in advance.**
   Even a well-calibrated *r* ≈ 0.8 supports ranking/screening messages for
   human testing, not estimating population PME or behavioural effects.
   Effect-size overestimation in the persona literature reinforces this
   boundary.
5. **Methodological supervision and a human benchmark are the binding
   constraints**, not access to a simulation technique: calibration design,
   persona/agent evaluation, subgroup fairness analysis and the human PME
   data are what a credible validation study needs. A small pilot in adults
   aged 20 years and over with human PME ratings would directly test
   feasibility of the calibrated design in the target language and topic.

### 4.4 Limitations

Formal-v1 limitations are extensive and stated here so they cannot be
detached from the results: (1) **Machine screening and extraction.** Full-text
screening was a single AI pass (8 batches) and extraction a single machine
pass with locators — not independent dual human screening/extraction and not
person+machine dual screening. The review lead's calibration check (50
title/abstract excludes plus include/maybe verification) and human
verification of extracted values are outstanding and may change counts and
effects. (2) **Incomplete retrieval and searching.** Thirteen of 89 reports
were not retrieved (1 awaiting institutional access — Cui et al. main text, supplementary information only retrieved; 12 mostly preprint-only, several possibly eligible from abstracts);
ACM Digital Library was not searched and the OpenAlex/DBLP supplementary
rerun is pending, so PRISMA totals are provisional. (3) **No poolable
evidence base within strata.** Only 6 Fisher-z-ready effects from 3 studies,
in three different simulation-type/domain strata with dependent pairs,
preclude pooling (formal deviation, §2.7) and all subgroup/moderator tests; narrative synthesis
of heterogeneous accuracy metrics cannot substitute for a prespecified
quantitative synthesis of non-correlation outcomes. (4) **Risk of bias machine-assessed only**
for the 36 included studies (Low 0, Some concerns 12, High 24), pending dual
human verification. (5) **Health evidence is sparse**
(3/36 studies; one correlation study, calibrated), limiting directness for
health-communication and heated-tobacco applications. (6) English/Chinese
language restriction and the E4 eligibility borderline (24 full-text
exclusions) may exclude relevant validation designs. (7) Registration is
deferred, so prespecification rests on dated protocol files rather than a
public timestamp. None of these limitations is remediable by re-analysis of
the current files; they require retrieval, human verification and completion
of the review.

### 4.5 Conclusions

Across 36 included studies, LLM simulation of human responses to persuasive
messages and experimental manipulations often replicates effect direction,
frequently exaggerates effect magnitude, and replicates interaction effects
poorly — but formal-v1 finds **no defensible pooled correlation** for persona
simulation, calibrated prediction or health communication, because only
three studies report Fisher-z-ready correlations, each in a different
simulation-type/domain stratum (formal deviation from the prespecified
pooling rule, §2.7). The single health correlation study is calibrated
prediction, not persona role-play. Retrieval of the 13 missing reports,
human calibration/verification, completion of the remaining searches,
registration, dual human risk-of-bias assessment and a prespecified
synthesis for non-correlation accuracy metrics are required before any
pooled accuracy claim, and before LLM simulation is used to pretest
heated-tobacco or other health messages beyond hypothesis generation and
triage for human testing.

## 5. Other information

**Registration:** deferred (20 December 2026); OSF recommended, not yet
submitted. No registration number exists; none should be cited.
**Protocol:** `01_protocol/` and `06_analysis/analysis-plan.md` v0.1 in the
project repository; deviations (machine screening/extraction, no pooling)
are logged in §2.3–§2.7 above. **Funding:** none recorded for this draft; to
be completed by the review lead. **Competing interests:** none recorded; to
be completed by the review lead. **Data and code availability:** formal-v1
screening report and decisions (`03_screening/formal-v1/ft-screening/`),
extraction (`05_extraction/formal-v1/extraction.csv`, 102 rows), analysis
assessment (`06_analysis/formal-v1/results.md`,
`fisher-z-ready-effects.csv`) and search logs are retained in the project
directory; pilot files are retained separately and superseded. Public
archiving to accompany registration. **Author contributions:** to be
completed by the human review team; AI contributions are disclosed below and
do not constitute authorship.

### AI use disclosure (RAISE principles)

Consistent with RAISE (Responsible AI in Evidence Synthesis) guidance, AI use
is disclosed by stage, with human accountability retained by the review lead.
An AI assistant (Muse) was used to: draft the protocol, eligibility
criteria, search plan and analysis plan; execute API and targeted
web/preprint searching and merge manual institutional exports supplied by the
review lead; perform full-text screening as a **single machine pass in 8
parallel batches** and extraction as a **single machine pass with mandatory
locators** (explicitly not independent dual human screening/extraction and
not person+machine dual screening); assess Fisher-z poolability and decide
against pooling; and draft/update this manuscript from the project files.
AI outputs are drafts requiring human verification: the calibration check
and verification of screening decisions and extracted values are outstanding,
risk of bias was machine-assessed for the 36 included studies pending human verification, and the
manuscript is labelled FORMAL-V1 DRAFT — MACHINE-SCREENED, PROVISIONAL, NOT
FOR SUBMISSION OR CITATION for those reasons. No AI system is an author;
responsibility for the review's methods, data and conclusions rests with the
human review team. For the final review, AI use in screening/extraction must
be prespecified in the registered protocol, validated against human decisions
on a calibration set, logged with tool/version/prompts, and reported per
RAISE items. Project files (search logs, screening decisions, extraction
table with locators, analysis assessment) constitute the audit trail.

### PRISMA 2020 reporting note

Title, structured abstract, rationale, objectives, eligibility, information
sources, search strategy, selection, data collection, data items, risk of
bias, effect measures, synthesis methods, certainty approach, selection
results (full-text segment), characteristics, individual results, synthesis
assessment, reporting-bias assessment, certainty, discussion, limitations,
conclusions, registration, protocol, funding, competing interests and
data/code availability are reported above. Items that cannot yet be completed
— final upstream PRISMA counts (a provisional flow diagram is
included as Figure 1), excluded full-text list
finalised after human calibration, risk-of-bias results for the 36 studies,
formal certainty rating, complete verified reference list and registration
number — are explicitly flagged as pending rather than omitted silently.

## References

### Included studies (n=36)

Bibliographic details are as recorded in the project search/extraction
files (record IDs in brackets) and require verification against full texts
before submission; DOIs are given where recorded.

1. Aher, Gati V.; Arriaga, Rosa I.; Kalai, Adam Tauman (2023). Using Large Language Models to Simulate Multiple Humans and Replicate Human Subject Studies. https://doi.org/10.48550/arXiv.2208.10264 [record SUPP0005]

2. Alekseenko, I.; Dagaev, D.; Paklina, S.; Parshakov, P. (2025). Strategizing with AI: Insights from a beauty contest experiment. *Journal of Economic Behavior and Organization*. https://doi.org/10.1016/j.jebo.2025.107330 [record M1817]

3. Ashokkumar, A.; et al. (2026). Large language models can predict the results of social science experiments. https://doi.org/10.1038/s41586-026-10742-x [record SUPP0003]

4. Bickley, S.J.; Chan, H.F.; Dao, B.; Torgler, B.; Tran, S.; Zimbatu, A. (2025). Comparing human and synthetic data in service research: using augmented language models to study service failures and recoveries. *Journal of Services Marketing*. https://doi.org/10.1108/jsm-11-2023-0441 [record M1639]

5. Bojić L, Felfernig A, Dinić B, Ilić V, Rettinger A, Mevorah V, Trilling D. (2026). Persona-prompted LLM agents achieve modest but genuine prediction of human social media reactions. https://doi.org/10.1038/s41598-026-66277-8 [record SUPP0019]

6. Chen Yaoyu; Hu Yuheng; Lu Yingda (2024). Simulating Field Experiments with Large Language Models. https://doi.org/10.2139/ssrn.4929378 [record SUPP0022]

7. Chen Yaoyu; Hu Yuheng; Lu Yingda (2025). Predicting Field Experiments with Large Language Models. https://doi.org/10.2139/ssrn.5389144 [record SUPP0020]

8. Chen, Y.; Lei, M.; Liu, Z.; Tang, M.; She, J. (2026). Can AI reflect public opinion? Evidence from replicating Hainmueller and Hopkins’ immigration experiment with LLMs. *Computers in Human Behavior*. https://doi.org/10.1016/j.chb.2026.108967 [record M0370]

9. Cherep, M.; Maes, P.; Singh, N. (2026). AI agents are sensitive to nudges. *Proceedings of the National Academy of Sciences of the United States of America*. https://doi.org/10.1073/pnas.2537030123 [record M0996]

10. Cui, Ziyan; Li, Ning; Zhou, Huaikang (2024). Can AI Replace Human Subjects? A Large-Scale Replication of Psychological Experiments with LLMs. https://doi.org/10.2139/ssrn.4940173 [record SUPP0009]

11. Das, A.K.; Bearfield, C.X.; Mueller, K. (2025). Leveraging Large Language Models for Personalized Public Messaging. *Conference on Human Factors in Computing Systems - Proceedings*. https://doi.org/10.1145/3706599.3720018 [record M1987]

12. Davood Wadi; Yu Ma (2026). Training decision models for simulating human respondents. https://doi.org/10.48550/arXiv.2611.31613v2 [record SUPP0025]

13. Donkers, T.; Ziegler, J. (2026). How Humans and LLMs Differ in Processing Uncertainty in Polarized Discourse. *UMAP 2026 - Proceedings of the 34th ACM International Conference on User Modeling, Adaptation and Personalization*. https://doi.org/10.1145/3774935.3806174 [record M0828]

14. Donkers, T.; Ziegler, J. (2026). Uncertainty perception by humans and LLMs in a multi-agent social network simulation. *CEUR Workshop Proceedings*. CEUR Workshop Proceedings, Vol-4266. https://ceur-ws.org/Vol-4266/paper09.pdf [record M0949]

15. Doudkin, A.; Pataranutaporn, P.; Maes, P. (2025). From Synthetic to Human: The Gap Between AI-Predicted and Actual Pro-Environmental Behavior Change After Chatbot Persuasion. *CUI 2025 - Proceedings of the 2025 ACM Conference on Conversational User Interfaces*. https://doi.org/10.1145/3719160.3736610 [record M1845]

16. Eyi, S.U.; Zhuang, J. (2026). Can Large Language Models Reason Strategically? Evidence From Attacker-Defender Signaling Games. *Risk Anal*. https://doi.org/10.1111/risa.70284 [record M0061]

17. Filippas, A.; Horton, J.J.; Manning, B.S. (2024). Large Language Models as Simulated Economic Agents: What Can We Learn from Homo Silicus?. *EC 2024 - Proceedings of the 25th Conference on Economics and Computation*. https://doi.org/10.1145/3670865.3673513 [record M2675]

18. Guler, N.; Cahalane, M.; Kirshner, S.; Vidgen, R. (2026). Algorithms have algorithm aversion. *Industrial Management and Data Systems*. https://doi.org/10.1108/imds-01-2025-0002 [record M1236]

19. Han, J.; Battu, B.; Romić, I.; Rahwan, T.; Holme, P. (2025). Static network structure cannot stabilize cooperation among large language model agents. *PLOS One*. https://doi.org/10.1371/journal.pone.0320094 [record M1689]

20. Kolluri, A.; Wu, S.; Park, J. S.; Bernstein, M. S. (2025). Finetuning LLMs for Human Behavior Prediction in Social Science Experiments. https://doi.org/10.18653/v1/2025.emnlp-main.1530 [record SUPP0015]

21. Lu, Y.; Hsu, T.-Y.; Gu, H.; Cui, L.; Xie, Y.; Headden, W.P.; Yao, B.; Veeragouni, A.; Liu, J.; Nag, S.; Wang, J.; Wang, D. (2026). Agent A/B: Automated and Scalable A/B Testing on Live Websites with Interactive LLM Agents. *Conference on Human Factors in Computing Systems - Proceedings*. https://doi.org/10.1145/3772363.3799039 [record M0992]

22. Ozpinar, A.; Baygul Ozpinar, S. (2026). SAPIENT: A Multi-Agent Framework for Corporate Reputation Intelligence Through Sentinel Monitoring and LLM-Based Synthetic Population Simulation. *Systems*. https://doi.org/10.3390/systems14040425 [record M0885]

23. Pilli, S.; Nallur, V. (2026). Emulating Aggregate Human Choice Behavior and Biases with GPT Conversational Agents. *Conference on Human Factors in Computing Systems - Proceedings*. https://doi.org/10.1145/3772318.3791835 [record M0764]

24. Polachek Solomon W.; Romano Kenny; Tonguc Ozlem (2024). Homo-Silicus: Not (Yet) a Good Imitator of Homo Sapiens or Homo Economicus. https://doi.org/10.2139/ssrn.5062344 [record SUPP0016]

25. Rieger, T.; Roesler, E. (2026). ChatGPT Is a People Pleaser, Especially When Taking Human vs. AI Advice. *Conference on Human Factors in Computing Systems - Proceedings*. https://doi.org/10.1145/3772363.3798923 [record M0720]

26. Shapira, E.; Madmon, O.; Apel, R.; Tennenholtz, M.; Reichart, R. (2025). Human Choice Prediction in Language-based Persuasion Games: Simulation-based Off-Policy Evaluation. *Transactions of the Association for Computational Linguistics*. https://doi.org/10.1162/tacl.a.16 [record M1952]

27. Sheeran Paschal; Kenny Alexander; Bermudez Andrea; Gray Kurt; Galper Emily F.; Boynton Marcella; Noar Seth M. (2024). Artificial Intelligence Simulation of Adolescents' Responses to Vaping-Prevention Messages. https://doi.org/10.1001/jamapediatrics.2024.0274 [record SUPP0002]

28. Sreedhar, K.; Cai, A.; Ma, J.; Nickerson, J.V.; Chilton, L.B. (2025). Simulating Cooperative Prosocial Behavior with Multi-Agent LLMs: Evidence and Mechanisms for AI Agents to Inform Policy Decisions. *International Conference on Intelligent User Interfaces, Proceedings IUI*. https://doi.org/10.1145/3708359.3712149 [record M1798]

29. Wali & Tayyab (2026). Before You Poll with LLMs: A Deliberative Diagnostic Framework. https://doi.org/10.48550/arXiv.2609.15849 [record PUB019]

30. Wang, H.; Zhu, S. (2026). From institutional trust to AI adoption: a trust transfer and risk perception model of AI-enabled public service acceptance in China's digital government context. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2026.1860895 [record M2038]

31. Xiong (2025). Understanding AI-generated experiments in tourism: replications using GPT simulations. https://doi.org/10.1177/00472875241275945 [record SUPP0026]

32. Xuan, Z.; Wu, Y.; Xu, X.; Namboodiri, V.; Chuah, M.C.; Yang, Y. (2025). Design and Evaluation of Generative Agent-based Platform for Human-Assistant Interaction Research: A Tale of 10 User Studies. *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*. https://doi.org/10.1145/3770661 [record M2184]

33. Yeykelis et al. (2024). Using Large Language Models to Create AI Personas for Replication and Prediction of Media Effects: An Empirical Test of 133 Published Experimental Research Findings. https://doi.org/10.48550/arXiv.2408.16073 [record PUB018]

34. Yoo, K.; Haenlein, M.; Hewett, K. (2025). A whole new world, a new fantastic point of view: Charting unexplored territories in consumer research with generative artificial intelligence. *Journal of the Academy of Marketing Science*. https://doi.org/10.1007/s11747-025-01097-2 [record M2009]

35. Zhang Runze; Zhang Xiaowei; Zhao Mingyang (2026). Predicting Effects, Missing Distributions: Evaluating Large Language Models as Human-Behavior Simulators in Operations Management. https://doi.org/10.1287/ijds.2025.0124 [record SUPP0004]

36. Zhang, B.; Li, J.; Hortaçsu, A.; Ye, X.; Chernozhukov, V.; Ni, A.; Huang, E.W. (2026). Agentic Economic Modeling. *Proceedings of the Annual Meeting of the Association for Computational Linguistics*. https://doi.org/10.18653/v1/2026.acl-industry.80 [record M1123]

### Methods and excluded reports cited

Page MJ et al. The PRISMA 2020 statement: an updated guideline for reporting
systematic reviews. *BMJ* 2021;372:n71. https://doi.org/10.1136/bmj.n71

Campbell M et al. Synthesis without meta-analysis (SWiM) in systematic
reviews: reporting guideline. *BMJ* 2020;368:l6890.
https://doi.org/10.1136/bmj.l6890

Excluded reports cited for transparency: VirTLab chapter, *Adaptive
Instructional Systems* proceedings, DOI 10.1007/978-3-031-92970-0_20;
Cognitive Biases and Artificial Intelligence, *NEJM AI*,
DOI 10.1056/AIcs2400639 (abstract only).

---

*End of formal-v1 draft. Next steps: retrieve the 13 missing reports
(institutional access for 1); human calibration check and verification of
screening/extraction; OpenAlex/DBLP supplementary rerun and ACM search;
lock and register protocol (OSF); dual human verification of machine risk-of-bias assessment;
prespecified synthesis for non-correlation accuracy metrics; re-assess
pooling only if enough Fisher-z-ready studies accumulate within strata to
estimate τ² credibly (k=3 across three strata was not pooled; formal
deviation, §2.7).*



