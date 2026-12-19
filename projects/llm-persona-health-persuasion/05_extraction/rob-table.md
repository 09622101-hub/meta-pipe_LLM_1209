# RoB Table (pilot, adapted QUADAS-like tool per rob-form.md) — SIMULATION
Date: 2026-12-20 · Assessed from web-candidates.md source-checked info only;
most signalling items are Unclear without full text. Human dual assessment
required. Judgements: Low / Some concerns / High. No summary score.

| Study | D1 Human benchmark | D2 Model/version | D3 Prompt/persona | D4 Sampling/runs | D5 Outcome/analysis | D6 Flow/timing | Overall | Applicability |
|---|---|---|---|---|---|---|---|---|
| Sheeran et al. 2024 | Low | Some concerns | Low | Some concerns | Low | Low | **Some concerns** | Low concern (health) |
| Bhattacharyya et al. 2026 | Some concerns | Some concerns | Some concerns | Some concerns | High | Some concerns | **High** | High concern (non-health) |
| Argyle et al. 2023 | Some concerns | Some concerns | Some concerns | Some concerns | High | Some concerns | **High** | High concern (non-health) |
| Dillion et al. 2023 | Some concerns | Some concerns | Some concerns | Some concerns | Some concerns | Some concerns | **Some concerns** | High concern (non-health) |
| Ashokkumar et al. 2026 / Hewitt WP | Low | Some concerns | Some concerns | Some concerns | Some concerns | Some concerns | **Some concerns** | High concern (non-health) |
| Peng et al. 2025 | Low | Some concerns | Some concerns | Some concerns | Some concerns | Low | **Some concerns** | High concern (non-health) |
| Cho & Lee 2026 | Some concerns | Some concerns | Low | Some concerns | High | Some concerns | **High** | High concern (non-health) |

## Rationale (pilot, source-checked info only)
- **Sheeran:** same messages/ads, seeded items excluded from evaluated set
  (38/46, 202/220) so no calibration leakage (D3 Low); GPT-4.0 named but
  snapshot/temperature/prompt verbatim Unclear (D2/D4 Some); CIs reported (D5 Low).
- **Bhattacharyya:** subgroup r reported (0.71/0.69 young vs 0.22–0.25 older)
  but paired-unit n NR in source checked and headline is the maximum subgroup
  r (D5 High for selective/max reporting risk).
- **Argyle:** tetrachoric whole-sample r 0.90–0.94 coexists with pure-
  independent subgroup r 0.31/0.41/0.02; headline masks subgroup failure (D5
  High); GPT-3 era model, version details Unclear here.
- **Dillion:** calibrated on 16 scenarios, r=0.95 over 464; authors call it
  "just one anecdote", opinion-article format; contamination (published moral
  scenarios in training data) Unclear (D1 Some).
- **Ashokkumar/Hewitt:** preregistered nationally representative experiments
  (D1 Low); version discrepancy Nature (469 effects, r NR in abstract) vs WP
  (476, r=0.85) and systematic effect-size overestimation must be carried into
  analysis (D5/D6 Some).
- **Peng:** 19 preregistered studies, same-human benchmark (D1/D6 Low);
  average r=0.197 across 164 outcomes needs per-outcome data (D5 Some).
- **Cho & Lee:** persona ladder + prespecified 0.80 threshold (D3 Low), but
  extracted r=0.72 is the best of 21 cells, all below composite criterion
  (D5 High for best-cell selection).
- Applicability High concern for non-health studies reflects the health-
  communication subgroup question only, not study quality.
