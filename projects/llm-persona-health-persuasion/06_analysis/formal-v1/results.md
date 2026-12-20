# Analysis — formal-v1 (2026-12-20): no pooled estimate

Method follows pilot `06_analysis/analysis.py` (Fisher-z, REML/DL,
modified Hartung–Knapp, prediction interval) **in principle**, but the
formal-v1 Fisher-z-ready set does not support pooling:

- Fisher-z-ready: **5 effects from 2 studies** (`fisher-z-ready-effects.csv`).
  Sheeran et al. 2024 (calibrated prediction, health): r=0.84 [0.71, 0.91],
  n=38 messages; r=0.53 [0.42, 0.62] and r=0.83 [0.78, 0.87], n=202 ads
  (dependent pair, same benchmark). Wang & Zhu (persona simulation,
  non-health): r=0.803 [0.30, 0.96] and r=0.875 [0.50, 0.97], n=9 scenario
  cells (dependent pair; alignment partly built in by directional
  calibration rules).
- One-effect-per-study leaves k=2 studies, one calibrated/health and one
  persona/non-health: a random-effects pool would be uninterpretable, τ²/HK
  unidentifiable in any informative sense, and the persona-vs-calibrated and
  health-subgroup contrasts each rest on a single study. **No pooled r is
  reported.** Pilot effects (5 effects/3 studies) were not mixed in.
- Descriptive headline instead: where Pearson r with paired-unit n is
  reported at all (2/33 included studies), r is high but imprecise and
  design-dependent (calibration seeding, image input, built-in alignment).
  The modal accuracy evidence in this literature is replication/direction
  rates and both-arm effects, which consistently show direction replication
  with magnitude exaggeration (see extraction report). Any future pooling
  needs the 16 not-retrieved reports (incl. Ashokkumar/Hewitt Nature version
  SUPP0003 and Cui published version SUPP0001), author queries for paired-unit
  n, and a prespecified approach for non-r accuracy metrics.
