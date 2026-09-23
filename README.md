# Rare-Disease Spillover After Medical AI Unlearning

<!-- After the Zenodo release, replace XXXXXXX with the version DOI -->
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)

Code, fixed split manifests, compact per-image predictions, bootstrap
distributions, training histories and result tables for:

> I. H. Kinalioglu. *Rare-Disease Spillover After Medical AI Unlearning: A Safety
> Audit and Mitigation Framework for Healthcare Model Maintenance.*
> International Journal of Data Science and Analytics (submitted).

The study audits how deletion-related updates of a ResNet-50 classifier affect
rare diagnoses relative to aggregate utility (RDSI), on HAM10000 with
ChestX-ray14 and CXR-LT external validation. It compares approximate unlearning
procedures, ordinary retain-only retraining, fresh retain-only retraining with
RareCE weight 0.25, and paired full-data / retain-only encoder anchors with a
replay control.

## Quick start: reproduce the reported numbers

No GPU, images or checkpoints are needed. From the repository root:

    pip install -r requirements_analysis.txt      # or: conda env create -f environment.yml
    python revision3/recalculate_from_predictions.py --bootstrap
    python revision3/summarize_control_checks.py
    python revision3/plot_current_figures.py
    python revision3/rebuild_cxrlt_manifests.py

These recompute metrics, paired probability distances, stored out-of-fold
attack AUC and all uncertainty schemes from compact arrays; regenerate both
matched-retraining contrasts (0.165 primary sweep, 0.148 paired full-data
anchor), classwise precision/recall and the training-budget audit; redraw
Figures 2–4; and verify the CXR-LT partitions. Outputs are written to
`revision3/recomputed_from_compact/` and `revision3/reproduced_figures/`
(git-ignored). See `RUN_ORDER.md` and `RESULTS_MAP.md` for the mapping from
manuscript tables to files.

## Retraining

`notebooks/NB01`–`NB12` are the original pipeline and
`notebooks/NB14_targeted_retraining_and_anchor_controls.ipynb` is the
12-run control experiment (fresh retain-only + RareCE, paired full-data-encoder
anchor, paired retain-only-encoder anchor, paired replay; seeds 7, 42, 123).
The executed NB14 source is also in `revision3/verified_results/training_source.py`,
and `run_metadata.json` records its environment (Tesla T4, PyTorch 2.10.0+cu128).

The notebooks were executed on Kaggle. Their `/kaggle/input/...` paths point to
the public HAM10000 dataset (`kmader/skin-cancer-mnist-ham10000`) and to the
author's intermediate-output datasets (for example `p1-nb02-output`), which
contain model checkpoints and are not part of this release. To retrain, run the
pipeline in order (NB01 → NB02 → NB09 → …) to regenerate those inputs, and edit
the input paths at the top of each notebook.

## Repository layout

| Location | Role |
|---|---|
| `revision3/verified_results/` | Authoritative current results: compact predictions, OOF scores, training histories, centroids, paired comparisons, bootstrap arrays |
| `revision3/*.py` | Reproduction, figure and verification scripts |
| `notebooks/` | Experimental pipeline (NB01–NB12) and control training (NB14); NB13 is an audit of existing outputs |
| `data/ham10000_split_manifests/` | Lesion-disjoint train/validation/test partitions and the four deletion scenarios |
| `data/cxrlt_subset_manifests/` | CXR-LT cohort and subject-level partitions (identifiers only) |
| `results/`, `revision3/derived/` | Historical outputs; superseded wherever prediction-level results exist |
| `archive/` | Superseded notebooks, documents and a mislabelled revision-2 control, kept for provenance |

## What is not included

Raw images, CXR-LT / MIMIC-CXR finding labels and image paths, full per-image
embeddings and trained model weights. See `MODEL_AND_DATA_SAFETY_CARD.md`.

## Licence

Code: MIT (`LICENSE`). Dataset-derived files remain under their source
datasets' terms; see `data/DATA_LICENSES.md`.

## Versions

- v3.0.0 — third revision: matched RareCE retraining and centroid-source
  controls, prediction-level recalculation, identifier-only CXR-LT manifests.
- Earlier version: https://doi.org/10.5281/zenodo.22481660

## Citation

See `CITATION.cff`.
