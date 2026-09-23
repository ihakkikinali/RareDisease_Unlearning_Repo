# Run order

## Numerical reproduction (CPU, no images)

1. `python revision3/recalculate_from_predictions.py --bootstrap` — verifies metrics, distances, stored OOF attack AUC and all uncertainty schemes from compact arrays.
2. `python revision3/summarize_control_checks.py` — regenerates both matched-retraining contrasts, classwise metrics and the epoch-budget summary.
3. `python revision3/plot_current_figures.py` — redraws Figures 2–4.
4. `python revision3/rebuild_cxrlt_manifests.py` — rebuilds and checks the CXR-LT subject-level partitions. Add `--labels <your_label_file.csv>` to reproduce the rare-correlated forget selection from your own credentialed labels.

## Retraining (GPU)

5. Run `notebooks/NB14_targeted_retraining_and_anchor_controls.ipynb` with a GPU to reproduce the completed 12-run control experiment. It requires the HAM10000 images and the baseline and retain-only checkpoints produced by NB02 and NB09 (not distributed).

The original pipeline is NB01 partitions, NB02 baseline, NB03 unlearning, NB04 utility, NB05 mitigation/audits, NB06–NB07 external datasets, NB08 aggregation, NB09 ordinary retain-only retraining, NB10 deletion scenarios, NB11 component ablation and NB12 attack sensitivity.

NB13, `revision3/recalculate_from_archived_results.py` and `plot_revised_figures.py` describe an earlier aggregate-only stage. Their outputs do not override `revision3/verified_results/`. The revision-2 NB13 wrapper and its outputs (in `archive/`) did not implement a matched retraining control; the fresh RareCE retraining experiment is NB14.
