# Stage 03–05 Pilot Screening/Extraction Summary — SIMULATION
Date: 2026-12-20 · Project: llm-persona-health-persuasion

> **Integrity label:** This is a single-agent dual-role *simulation* to pilot the
> forms (Reviewer A = strict E4 reading; Reviewer B = lenient choice/intention
> reading; Extractor 1/2 likewise). It is **not** independent dual human
> screening/extraction and must not be reported as such. Human verification of
> every decision/value against full text is required before formal use.

## Eligibility update applied
English + Chinese, no date limit (inception to formal search date), per
`01_protocol/search-plan.md`; `01_protocol/eligibility.md` updated 2026-12-20 to match.

## Pilot set definition (not the formal search)
- Web/preprint candidates: all 20 from `02_search/round-01/web-candidates.md`
  (title/abstract-level source checked there).
- PubMed top candidates: 10 records — all 8 from targeted queries Q2 (1) +
  Q4 (2) + Q5 (5), plus 2 title-relevant records (P09 Q6 social-desirability
  questionnaire study; P10 Q1 AI-agents-nudges). PubMed decisions are
  **title-only** (no abstracts in pilot files).
- Known search incompleteness (from `02_search/round-01/log.md`): Scopus/
  Embase/PsycINFO/WoS/ACM manual exports missing; preprint search targeted,
  not exhaustive; backward citation pending. Count inconsistency in search
  files: log.md/results.csv = 152 retrieved / 151 deduped vs
  pubmed-results.md = 629 unique PMIDs across 7 queries (reconciliation note
  in that file). **PRISMA counts below are pilot counts only, not final.**

## PRISMA pilot counts
| Stage | n |
|---|---:|
| Pilot records screened (20 web + 10 PubMed top) | 30 |
| Duplicates within pilot set | 0 |
| Excluded at TA (adjudicated) | 11 (E1=5, E4=5, E5=1) |
| Awaiting full text (maybe) | 2 (P05, P10) |
| Included (adjudicated, abstract/title level) | 17 |
| Included with extractable r in source checked | 7 studies |
| Included without r in source checked (need FT) | 10 studies |
| Effect rows extracted (adjudicated) | 13 |
| Fisher-z-ready effects (Pearson-type r + paired-unit n) | 5 |

## Agreement (simulation)
- 3-category (include/maybe/exclude): agreement 76.7%, Cohen's κ = 0.60
- Binary (retrieve=include+maybe vs exclude): agreement 80.0%, κ = 0.55
- Disagreements: 7/30 — concentrated on E4
  survey-mimicry borderline (Argyle, Bisbee, Santurkar, Marciaga, synthetic
  HRQoL) and title-only PubMed records. This is the calibration issue to
  resolve with human screeners before formal screening.

## Included studies (17)
Web W01–W04, W06–W08, W11–W20 except W05/W09/W10 excluded. Health subgroup:
Sheeran 2024, Han 2026, Xu 2026, Khaokaew 2025, Wang 2026 (mixed incl.
public health). No PubMed top candidate was included at title level;
P05/P10 await full text.

## Effects ready for Fisher-z (5 effects, 3 studies)
Sheeran 2024: r=0.84 (n=38 messages), 0.53 (n=202 ads), 0.83 (n=202, same
benchmark as 0.53 — dependency). Dillion 2023: r=0.95 (n=464 scenarios;
r type to verify at FT). Ashokkumar/Hewitt WP: r=0.85 (n=476 effects;
WP version, r type to verify). All other extracted r lack paired-unit n,
are tetrachoric (Argyle), are subgroup/best-cell values, or are an average
correlation (Peng) — not Fisher-z-ready as extracted.
