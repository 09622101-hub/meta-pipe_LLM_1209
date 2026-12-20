# Extraction report — formal-v1 (2026-12-20)

Machine extraction (single AI pass per batch, locators mandatory), following
`05_extraction/extraction-form.md` fields in condensed form. **Not dual
extraction; human verification of numeric values still required** before any
manuscript use. Pilot `extractor_1/2.csv` and `effects.csv` untouched.

- `extraction.csv`: 99 effect rows from 33 included studies (headline +
  distinct secondary effects; not every model variant).
- Every numeric value carries a locator (PDF page/table/figure or PMC
  section + quoted value). Not-reported = NR; no n was inferred.
- **Fisher-z-ready: 5 effects / 2 studies only** — Sheeran et al. 2024
  (SUPP0002, calibrated, health): r=0.84 (n=38 messages), r=0.53 and r=0.83
  (n=202 ads, dependent pair); Wang & Zhu (M2038, persona): r=0.803 and
  r=0.875 (n=9 scenario cells each, dependent, alignment partly built in via
  directional calibration rules — sensitivity-exclude candidate).
- Why the other 94 rows are not Fisher-z-ready: accuracy is reported as
  replication/direction rates, both-arm effect sizes, MAPE/Wasserstein/MSE,
  MCC/κ, Spearman without numeric value, Pearson r without paired-unit n
  (M1952 r=0.79/0.65; M1845 r=−0.966 over strategy means, n not stated), or
  psychometric reliability r (M1639) that must not be pooled with
  experimental-effect accuracy.
- Recurring pattern across both-arm rows: **direction often replicated,
  magnitude exaggerated** (e.g. M0949/M0828 uncertainty d 1.27 human vs 6.34
  LLM; M1845 intention Δ≈0.007 human vs 0.11–0.19 simulated; SUPP0009 mean
  Fisher z 0.266 human vs 0.515 GPT-4; M0996 nudge acceptance overshoot),
  with outright reversals in a minority (M0720 algorithm appreciation,
  PUB019 outgroup displacement, M1236 human-advice WOA, M1689 network
  cooperation, SUPP0016 stake–cooperation).
- Replication-rate headlines: SUPP0009 Cui 156 experiments, GPT-4 main
  effects 72.7% / interactions 45.7%; PUB018 media-effects personas main
  effects 76% (84/111), interactions 27%; M2009 consumer-research silicon
  sampling 0 replicated under standard prompt (denominator NR);
  M1639 service experiments 10/30 hypotheses supported.
- Health includes (3): Sheeran (above); M1987 COVID-19 messaging conjoint —
  Spearman described as very strong but numeric rho NR, feature-importance
  shares extracted; SUPP0025 choice-trained models incl. vaccine/food-label
  sets — part-worth MSE reductions 12–99%, no r.
- Flags: M1952 is heuristic-mixture + LLM hybrid; SUPP0020 is direct outcome
  prediction (not persona/calibrated); M1236 figure values are HTML alt-text
  approximations; M1987 model naming inconsistent in source.
