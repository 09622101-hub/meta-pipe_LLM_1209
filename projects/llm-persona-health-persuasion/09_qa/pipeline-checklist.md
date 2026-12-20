# Pipeline Checklist — llm-persona-health-persuasion

Checked 2026-12-20 against meta-pipe_LLM_1209 projects (tdxd-neoadjuvant-bc, ici-breast-cancer, dlbcl-frontline-nma).

- [x] Stage dirs 00_overview–09_qa, TOPIC.txt, .ma_meta.json
- [x] 01_protocol pico/eligibility/outcomes/search-plan/competitor-scan
- [x] 02_search queries/log/manual exports; 03_screening formal-v1; 04_fulltext log
- [x] 05_extraction formal-v1 extraction.csv (102 rows, 36 studies), rob-form
- [x] 06_analysis analysis-plan, formal-v1 results, fisher-z-ready-effects
- [x] 07_manuscript manuscript.md (single-file, dlbcl precedent), Table 1/2, Figure 1/2, FIGURE_LEGENDS.md
- [ ] Split qmd sections + index.qmd + references.bib (tdxd/ici mature format) — pending submission stage
- [ ] RoB assessment for 36 studies; human calibration; ACM search; OSF registration
- [x] Counts consistent: 89 sought, 13 not retrieved, 76 assessed, 40 excluded, 36 included
- [x] SR + SWiM framing, no pooling, machine-screening disclosure (RAISE)
