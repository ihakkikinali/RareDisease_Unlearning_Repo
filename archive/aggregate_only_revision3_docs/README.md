# Rare-Disease Spillover After Medical AI Unlearning — Revision 3

This package accompanies the third IJDSA revision. It preserves existing experimental outputs and supplies a reproducible reporting audit. **No new model training, inference, or attack fitting was performed for this revision.**

## What the results support

The study reports differences between rare and overall predictive utility after deletion-related updates. RDSI is a derived reporting convention, not evidence of erasure. RareCE/replay recovers utility in the evaluated configurations. The current experiments do not establish valid deletion or an independent safety benefit of anchoring to a pre-deletion encoder.

The existing retain-only reference has forget accuracy 0.766100 (seed SD 0.012005), compared with 0.975270 (seed SD 0.014166) for the illustrative mitigation point. Near-chance retain–forget attack AUC does not resolve that discrepancy.

## Reproduce the revision calculations

```bash
python revision3/recalculate_from_archived_results.py
python revision3/plot_revised_figures.py
```

The first command reads stored CSVs and recovered split manifests. It requires NumPy and pandas, not a GPU or image dataset. The second also requires Matplotlib. The active NB13 notebook provides the same reporting workflow. Outputs are in `revision3/derived/` and `revision3/figures/`.

The original seeds 7, 42, and 123 are retained. Table 1 intervals resample paired seed summaries and are conditional on the fixed test partition. They are not image/lesion-bootstrap intervals.

## Corrections to the previous package

- The production NB01 notebook with grouped train/validation/test partitions was recovered and restored. The prior package contained a pilot NB01 version. Actual recovered manifests are under `data/ham10000_split_manifests/`.
- The old NB13 wrapper called the existing mitigation sweep and changed output labels. It was not fresh retain-only retraining with RareCE. The legacy source is in `archive/revision2/`; its CSVs remain in `archive/revision2_mislabelled_control_outputs/` solely for provenance.
- The active NB13 now performs only reporting calculations.
- RDSI-rel is the mean of class-specific Eq. (3) values, correcting the previously inconsistent pooled normalisation.
- Test-dependent candidate and ranking fields are historical exploratory summaries, not validation-only selection. Original CSV values are preserved.

## Missing evidence

There is no new retain-only-encoder anchor experiment or independent retain-only + RareCE 0.25 retraining control. Reference confidence, reference attack AUC, and exact mitigation-to-baseline probability distances cannot be recovered from the available aggregate files. Their absence is explicit in the manuscript and response.

The package excludes raw images, trained checkpoints, and sample-level model predictions. The exact CXR-LT subject/image subset manifest is not present, so that identical subset cannot be reconstructed from this package alone. Restricted resources remain subject to the original provider's access conditions.

## Contents

| Directory | Purpose |
|---|---|
| `notebooks/` | Existing NB01–NB12 pipeline, plus the reporting-only NB13 |
| `results/` | Original experiment outputs, without numerical alteration |
| `data/ham10000_split_manifests/` | Recovered identifiers, labels, localisation, and split manifest |
| `revision3/` | Recalculation, plotting, and derived audit tables |
| `archive/revision2/` | Superseded notebooks preserved for provenance |

The original manuscript cites Zenodo DOI `10.5281/zenodo.22481660`. This revision package has not been published to that archive. See `RUN_ORDER.md`, `RESULTS_MAP.md`, and `MODEL_AND_DATA_SAFETY_CARD.md`.
