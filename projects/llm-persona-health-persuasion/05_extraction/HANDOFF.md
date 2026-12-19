# HANDOFF — Stage 03–05 Pilot (llm-persona-health-persuasion)
Date: 2026-12-20

## What was done
Dual screening **simulation** (Reviewer A strict / B lenient, single-agent
dual-role — not independent human dual screening) of 20 web candidates +
10 PubMed top candidates; adjudication; dual extraction simulation for
7 included studies with extractable r; adjudicated effects.csv; pilot RoB
table; eligibility.md updated to English+Chinese, no date limit.
Nothing pushed/committed.

## Files
- `03_screening/reviewer_A.csv`, `reviewer_B.csv`, `adjudicated.csv`,
  `screening-summary.md`
- `04_fulltext/fulltext-log.md` (no FT retrieved; awaiting list)
- `05_extraction/extractor_1.csv`, `extractor_2.csv`, `effects.csv`,
  `discrepancy-log.md`, `rob-table.md`, this HANDOFF.md
- `01_protocol/eligibility.md` (language/date updated)

## Headline pilot numbers
Screened 30 → excluded TA 11 (E1=5, E4=5, E5=1), awaiting FT 2,
included 17 (5 health/mixed-health). Agreement 3-category 76.7%
(κ=0.60); binary retrieve-vs-exclude 80.0% (κ=0.55).
Extracted 13 effect rows from 7 studies; **Fisher-z-ready: 5
effects / 3 studies** (Sheeran ×3 with dependency, Dillion, Ashokkumar WP).

## Blockers / next steps for human lead
1. Formal search incomplete: Scopus/Embase/PsycINFO/WoS/ACM manual exports,
   exhaustive preprint search, backward citation. Resolve PubMed count
   inconsistency (151 deduped in log/results vs 629 unique in
   pubmed-results.md) before PRISMA reporting.
2. Human dual screening calibration on E4 borderline (survey choice/intention
   vs pure mimicry: Argyle included, Bisbee/Santurkar/Marciaga excluded here).
3. Retrieve full texts (P05, P10 + all included); verify r type (Dillion,
   Ashokkumar), paired-unit n (Bhattacharyya, Argyle, Cho), per-outcome r
   (Peng), Nature-version r (Ashokkumar), LLM r (Wang — not 0.71).
4. Human dual extraction + RoB with support quotes/locators; this pilot's
   RoB is mostly Unclear-driven Some concerns.
5. Analysis must model dependency (Sheeran E02/E03 same benchmark; Argyle
   years; Bhattacharyya subgroups) and exclude tetrachoric/average/best-cell
   r from primary Fisher-z pool or handle in sensitivity analyses.
