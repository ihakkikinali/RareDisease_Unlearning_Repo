# Current prediction-level revision

verified_results/ is the authoritative source for all 51 model/seed snapshots, including the 12 completed new controls. It contains compact probabilities, OOF scores, split manifests, training histories, centroids, diagnostic comparisons and all uncertainty schemes.

From the repository root:

    python revision3/recalculate_from_predictions.py --bootstrap

All scalar metrics, paired probability distances, stored-OOF AUC and bootstrap arrays have been independently verified. The original source for fitting the attacks is saved_prediction_analysis.py. The executed control training source is verified_results/training_source.py; the same single cell is provided as notebooks/NB14_targeted_retraining_and_anchor_controls.ipynb.

Original source snapshots are identical to the earlier returned prediction update. The new rows extend the numerical record. Historical aggregate-only outputs remain under derived/ and the original results/ tree; current prediction-level results take precedence for matching experiments.
