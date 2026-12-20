# Full-text screening report — formal-v1 + supplementary (2026-12-20)

**Integrity label: machine FT screening, single AI pass (8 parallel batches).
This is NOT independent dual human screening and NOT person+machine dual
screening.** 蘇西's calibration check (50 TA excludes + include/maybe
verification) is still outstanding. Counts below are machine-screened counts.
Pilot files were not overwritten; all outputs are in formal-v1 subdirectories.
Not pushed to GitHub (awaiting main-chat decision).

## Scope and retrieval

89 records sought for full text: formal-v1 retrieve list 61
(`04_fulltext/formal-v1/fulltext-log-formal-v1.csv`) + supplementary
additional-retrieve 28 (`02_search/supplementary-2026-12-20/additional-retrieve.csv`).
No DOI/title overlap between the two sets.

Retrieval outcome:
- Local PDF full text screened: 63 (39 formal OA + 10 user/NTU-supplied PDFs
  copied to `04_fulltext/formal-v1/pdfs/<record_id>.pdf`, %PDF + first-page
  title verified for M0061, M0370, M0682, M0720, M0828, M1545, M1639, M2051,
  M2148, PUB014 + 14 supplementary OA/preprint PDFs downloaded legally from
  arXiv/OSF/PMC/Nature/ACL/IZA).
- OA HTML full text screened: 5 (M1236 Emerald CC-BY, M1614 AIS, M1742,
  SUPP0007, SUPP0002 Sheeran via PMC10964158).
- Record-type/abstract judgement: 5 (M0195 doctoral proposal, M2834
  dissertation record, PUB012 Nature Perspective, PUB016 TiCS Opinion/Review
  — all E5; PUB017 NEJM AI abstract-only user-supplied — E4, cognitive-bias
  differences are not message-persuasion/experimental-effect prediction accuracy).
- **Not retrieved: 16** = 4 pending 蘇西's NTU-access decision
  (SUPP0001 10.1038/s43588-025-00840-7, SUPP0003 10.1038/s41586-026-10742-x,
  SUPP0004 10.1287/ijds.2025.0124, SUPP0026 10.1177/00472875241275945;
  no paywall bypass attempted) + 12 abstract-only retrieval failures
  (mostly SSRN-only preprints with no legal alternative copy found:
  SUPP0010, SUPP0011, SUPP0012, SUPP0013, SUPP0014, SUPP0017, SUPP0024,
  SUPP0028, M0444, M0858, M1547, M2786). Several look potentially eligible
  from abstracts (SUPP0010, SUPP0011, SUPP0012, M2786) — see decisions CSV.

Updated retrieval log: `04_fulltext/formal-v1/fulltext-log-updated-2026-12-20.csv`
(original log untouched).

**Adaptive Instructional Systems item identified:** M2148 VirTLab chapter,
DOI 10.1007/978-3-031-92970-0_20; the volume (eBook ISBN 978-3-031-92970-0)
is *Adaptive Instructional Systems*, HCII 2025 AIS proceedings Part II.
Excluded per 蘇西's direction ("會議手冊，就排除"), coded E5. Not ambiguous.

## PRISMA full-text segment (provisional)

| Stage | n |
|---|---:|
| Reports sought for retrieval | 89 (61 formal-v1 + 28 supplementary) |
| Reports not retrieved | 16 (4 pending NTU decision + 12 OA retrieval failed) |
| Reports assessed for eligibility | 73 (68 full text + 5 record-type/abstract) |
| Reports excluded | 40 |
| **Studies included** | **33** (24 formal-v1 + 9 supplementary) |

Exclusions by code (hierarchy E5→E1→E2→E3→E4→E8):
E4 no persuasion/experimental-effect outcome 24; E5 not empirical primary
study 7 (incl. M2148 user-directed); E2 no human comparator 5;
E3 different stimuli 2; E1 LLM-as-persuader 2; E8 language 0.

Included by simulation type: agent_simulation 14, persona_simulation 11,
calibrated_prediction 5, silicon_sampling 2, unclear (direct outcome
prediction, SUPP0020) 1. **Health-flag includes: 3** — SUPP0002 Sheeran 2024
(vaping-prevention messages, calibrated), M1987 Das et al. (COVID-19 public
messaging conjoint, persona), SUPP0025 Wadi & Ma (choice-trained models incl.
vaccine/food-label datasets, calibrated).

**PRISMA totals are NOT final:** OpenAlex/DBLP supplementary rerun still
pending, ACM Digital Library not searched, 16 reports not retrieved,
calibration sample not yet human-checked.

## Verification

89/89 record_ids accounted for exactly once across 8 batches (no missing,
no duplicates; merged `ft-decisions.csv`). Extraction rows (99) come only
from the 33 includes; every include has ≥1 extraction row. Spot-checked
extracted values against source text (M2038 r=0.803/0.875, M1845 r=−0.966,
SUPP0009 72.7%, M0949 d=1.27 vs 6.34, PUB018 76%) — all located verbatim.

Dependency flags: SUPP0009 (Cui preprint) is likely the preprint of
SUPP0001 (published, not retrieved) — count once. M0828/M0949 share the same
122-person human benchmark. SUPP0020/SUPP0022 (Chen & Hu field-experiment
prediction) are related reports. Sheeran Study 2 text-only/text+image share
one ad set.
