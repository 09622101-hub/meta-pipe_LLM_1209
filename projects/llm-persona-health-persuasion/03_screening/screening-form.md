# Stage 03 — Screening Form
## llm-persona-health-persuasion

**Version:** 0.1 draft, 2026-12-20 · **Status:** template only; no screening done yet
**Linked protocol:** `../01_protocol/pico.yaml`, `eligibility.md`, `outcomes.md`, `search-plan.md`
**Registration:** deferred by user 2026-12-20 (OSF recommended; see `../01_protocol/registration-recommendation.md`). Do not treat this draft as registered.

> **Protocol inconsistency to resolve before screening starts:** `eligibility.md` still says
> "Any language with English abstract [TO CONFIRM]; 2020–2026 [TO CONFIRM]", whereas
> `search-plan.md` (confirmed 2026-12-20) says **English and Chinese; no date limit
> (inception to formal search date)**. This form follows `search-plan.md`. Update
> `eligibility.md` to match before the formal search, and record the change in a
> deviations log — do not screen on two different rules.

---

## 1. Review question (for screeners)

How accurately do LLM persona/role simulations (silicon sampling, synthetic
respondents, LLM agents) — and, coded separately, calibrated LLM prediction
seeded with human ratings — predict **human** responses to the **same**
persuasive messages or experimental manipulations? Cross-domain; health
communication is a prespecified subgroup.

The LLM must be the **simulated respondent / predictor**. Studies where the LLM
is the **persuader** acting on humans are a different question (see competitor
scan: Hoelbling et al. 2025; OSF czxwp) and are excluded.

Key precedent for calibration of screeners: Sheeran et al., *JAMA Pediatrics*
2024 — GPT-4 seeded with a few human perceived-message-effectiveness (PME)
ratings predicted remaining text-message ratings (r = 0.84). This is
**calibrated prediction, not persona-agent simulation**; it is *included* but
coded as a separate simulation type at extraction. Verify all details from the
full text at extraction; do not extract from memory or secondary summaries.

## 2. Screening workflow

| Stage | Unit | Screeners | Decision |
|---|---|---|---|
| 0. Deduplication | Record | 1 + software check | Duplicate removed, source databases retained |
| 1. Title/abstract (TA) | Record | 2 independent (person + machine per `search-plan.md`, see §6) | Include / Exclude / Maybe → full text |
| 2. Full text (FT) | Report | 2 independent humans preferred; if person+machine, human verifies every FT exclusion | Include / Exclude (one primary reason, §5) |
| 3. Study linkage | Study | 1, checked by 2nd | Multiple reports of one study linked under one `study_id`; preprint + journal version = one study, journal version primary |

- Screeners work **independently and blinded** to each other's decisions until
  both have submitted a batch.
- **Maybe = retrieve full text.** At TA stage, err toward inclusion: exclude
  only when clearly ineligible on title/abstract.
- No record is excluded at TA for missing statistics; extractability is a
  full-text judgement (and even then, see §4 item 6).

### Pilot / calibration (mandatory before formal screening)
1. Both screeners independently screen the same 50 TA records (or all records
   if fewer), deliberately including known edge cases (LLM-as-persuader,
   calibrated prediction, pure simulation, survey-mimicry without a
   persuasion/experimental outcome).
2. Compare, discuss every disagreement, amend this form's edge-case rules if
   needed, bump version, and re-screen pilot records under the final rules.
3. Report percent agreement and Cohen's κ for the pilot and for formal TA and
   FT screening. κ is a process diagnostic, not a quality threshold to game.
4. Repeat a 20-record calibration if a new screener joins or rules change.

## 3. Inclusion checklist (all must be YES at full text)

| # | Criterion | Operational definition |
|---|---|---|
| 1 | Empirical primary study | Original data/analysis. Reviews, editorials, commentaries, protocols excluded (reference lists checked, §5 code E7). |
| 2 | LLM as simulated respondent or calibrated predictor | Persona/role simulation, silicon sampling, synthetic respondents, LLM agents answering as participants, **or** LLM prediction seeded/calibrated with a subset of human ratings (Sheeran-type). |
| 3 | Human comparator on the **same** stimuli | Observed human responses to the same messages, vignettes, or experimental manipulations the LLM simulated/predicted. Historical/published human data are acceptable if stimuli match; code benchmark source at extraction. |
| 4 | Persuasion or experimental-effect outcome | Message ratings (e.g. PME, persuasiveness, attitude/intention after message), choice, behaviour intention, or an experimental treatment effect (condition contrast) in either arm. |
| 5 | Any domain | Health communication, politics, marketing/consumer, psychology/social, economics, other. Domain is coded, not an eligibility filter; health is the prespecified subgroup. |
| 6 | Extractable accuracy data | Correlation (Pearson/Spearman), rank agreement, direction agreement, effect sizes in both human and simulated arms, or data from which one of these can be derived (paired message-level means, t/F/d with n, scatter/figure data). If not reported but plausibly obtainable → "awaiting classification", contact authors (2 attempts, ≥2 weeks apart) before excluding as E6. |
| 7 | Language / date | English or Chinese (per `search-plan.md`); inception to formal search date. Preprints (arXiv/medRxiv/SocArXiv/OSF) eligible, flagged for sensitivity analysis. |

## 4. Exclusion criteria and edge-case rules

| Code | Primary exclusion reason (use exactly one at FT) | Edge-case guidance |
|---|---|---|
| E1 | LLM as persuader / intervention, no simulated-respondent benchmark | LLM chatbot persuading humans, LLM- vs human-generated message persuasiveness in human raters. Exclude even if persuasion outcome is present — wrong direction of the comparison. |
| E2 | No human comparator | Pure simulation, LLM-vs-LLM comparison, simulation validated only against theory or another model. |
| E3 | Human comparator but different stimuli | Human data from different messages/experiments than those simulated; no paired comparison possible. |
| E4 | No persuasion / experimental-effect outcome | General survey-response mimicry, demographic/psychometric benchmark, knowledge/QA benchmark, persona realism judged qualitatively — with no message-persuasion or experimental-effect outcome. If a paper reports both eligible and ineligible outcomes, include and extract only eligible outcomes. |
| E5 | Not an empirical primary study | Review/meta-analysis, editorial, commentary, protocol, methods paper with no validation data. |
| E6 | No extractable accuracy data | After full-text + supplement check and author contact (§3.6). Record what was missing (e.g. "r reported without n of paired units"). |
| E7 | Duplicate / companion report | Same study as an included report with no new eligible data. Link, do not count twice in PRISMA included studies. Reviews excluded under E5 also get reference-list checking; log yield separately. |
| E8 | Language other than English/Chinese | Only after checking for an English/Chinese version or translation. |
| E9 | Full text not retrievable | After library/ILL/author attempts; log attempts and dates. Keep distinct from E6. |

**Hierarchy for the single primary reason** (for PRISMA flow counts): apply in
order E5 → E1 → E2 → E3 → E4 → E8 → E9 → E6 → E7, i.e. the earliest
structural reason wins. Secondary reasons may be noted in free text but never
counted.

**Borderline rules**
- *Calibrated prediction vs persona simulation:* both included; never exclude
  Sheeran-type studies for lacking personas. Simulation type is an extraction
  moderator, and a sensitivity analysis excludes calibrated prediction.
- *Fine-tuned / trained-on-human-data models:* include; code training exposure
  and possible test-set leakage at extraction/RoB, do not exclude at screening.
- *Human benchmark is itself a prior published experiment* (e.g. LLM
  replication of published psychology experiments): include if the same
  manipulations and an effect/ratings comparison are reported.
- *Mixed human+LLM samples* (LLM augments human data): include only if a
  separable LLM-vs-human accuracy comparison is reported.
- *Conference papers / theses / reports:* include if empirical and extractable;
  flag publication type. Do not exclude on prestige or journal.

## 5. TA-stage quick screen

Exclude at TA only if the abstract clearly shows E1, E2, E4, or E5, or no LLM
simulation/prediction at all. Anything mentioning silicon sampling, synthetic
respondents, simulated participants, persona simulation, or LLM prediction of
message/experimental effects **with any hint of human comparison** goes to
full text.

## 6. Person + machine screening safeguards

`search-plan.md` specifies dual screening, person/machine. To keep that
defensible:
- The machine screener (model, version, date, prompt archived verbatim in
  `03_screening/`) screens independently; its decisions are logged, never
  silently merged.
- The human screener is blinded to machine decisions until submitting.
- **No record is finally excluded on machine decision alone at FT stage;**
  every FT exclusion is human-verified. At TA stage, machine-exclude +
  human-exclude = exclude; any include/maybe from either → full text.
- Validate the machine screener on the pilot set against human consensus
  before formal use; report sensitivity for inclusion. If it misses any
  consensus-include in the pilot, it may only be used to *prioritise* order,
  not to exclude.
- Archive the screening prompt and model version; a model update mid-screening
  requires re-validation on a fresh calibration set.

## 7. Data fields (one row per record; CSV/ spreadsheet header)

```csv
record_id,study_id,source_databases,doi,pmid_or_arxiv,title,authors,year,
publication_type,language,ta_screener1,ta_screener1_decision,ta_screener2,
ta_screener2_decision,ta_consensus,ft_retrieved,ft_screener1,
ft_screener1_decision,ft_screener2,ft_screener2_decision,ft_consensus,
primary_exclusion_code,secondary_notes,domain_prelim,simulation_type_prelim,
health_communication_flag,author_contacted_dates,final_status,date_decided
```

Allowed values: decisions ∈ {include, exclude, maybe}; `final_status` ∈
{included, excluded_TA, excluded_FT, awaiting_classification,
duplicate_linked}; `simulation_type_prelim` ∈ {persona_simulation,
calibrated_prediction, agent_simulation, unclear} (preliminary only —
definitive coding happens at extraction).

## 8. Conflict resolution

1. Screeners discuss; if resolved, log rationale in `secondary_notes`.
2. Unresolved → third reviewer (or, if unavailable, the human lead after a
   ≥1-week cooling-off re-read) adjudicates; adjudicator decision is final.
3. Rule changes arising from conflicts are added to §4, version-bumped, and
   applied retrospectively to already-screened records that the change could
   affect (re-screen, do not assume).

## 9. PRISMA accounting log (maintain continuously, not at the end)

| Count | n | Notes |
|---|---|---|
| Records identified per database | | PubMed / Scopus / Embase / PsycINFO / WoS / ACM DL / preprint servers / citation searching — each separately |
| Duplicates removed | | |
| Records screened (TA) | | |
| Records excluded (TA) | | |
| Reports sought / not retrieved | | E9 detail |
| Reports assessed (FT) | | |
| Reports excluded (FT) by code E1–E9 | | One primary code each (§4 hierarchy) |
| Studies included (reports) | | Studies ≠ reports; state both |
| Awaiting classification | | Author-contact pending; resolve before analysis lock |

## 10. Sign-off

- [ ] Eligibility language/date inconsistency resolved and `eligibility.md` updated
- [ ] Pilot screening done, κ reported, form version locked: ____
- [ ] Machine screener validated (if used) and prompt/version archived
- [ ] PRISMA log started at deduplication, not reconstructed later
