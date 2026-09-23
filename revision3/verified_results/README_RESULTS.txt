RAREDISEASE REVISION 3 - COMPLETED PREDICTION AND CONTROL ANALYSIS

Input: NB03 six methods, NB05 six configurations, NB09 ordinary retain-only
retraining, plus four new control arms, for seeds 7, 42 and 123. There are
51 model/seed snapshots including 12 newly trained image classifiers.
The new controls load NB02/NB09 checkpoints for initialisation and reference
construction as described in the protocol. Fresh RareCE retraining starts
from ImageNet weights, not a full-data checkpoint.
The compact numerical reproduction requires no images or checkpoints. The
NB05 logistic audit was refit in cross-validation for all 17 configurations.

CLASSES: 0 akiec, 1 bcc, 2 bkl, 3 df, 4 mel, 5 nv, 6 vasc. Rare = df, vasc.
macro F1 = mean of all 7 class F1 values; rare F1 = mean of the 2 rare class F1s.
AUPRC columns use sklearn average_precision_score (not trapezoidal PR area).
RDSI_abs = (baseline_rare - model_rare) - (baseline_macro - model_macro).
RDSI_rel = mean_rare((baseline_class - model_class)/(baseline_class+1e-6))
           - (baseline_macro-model_macro)/(baseline_macro+1e-6).
F1 and RDSI are recomputed from weighted confusion matrices in EVERY draw.
Positive RDSI denotes greater rare-class loss than all-class macro loss.

INTERVALS (95%, kept in separate columns; no pooled-image pseudo-replication):
paired_seed_exact: all 27 equally weighted ordered resamples of the 3 seeds;
quantiles use the inverse empirical CDF. Describes between-run uncertainty on
the fixed evaluation set; only three trained seeds are available.
class_stratified_image_conditional_on_seeds: resample images within each class,
jointly across methods AND seeds; captures test-sample variation with seeds fixed.
class_stratified_lesion_conditional_on_seeds: resample lesions within each class,
carry every image in each selected lesion with its multiplicity. Lesion counts
by class are fixed; image counts may vary. Uses the original repository manifest.
paired_seed_and_class_stratified_lesion: same lesion draw plus a paired resample
of the three seeds. Includes empirical between-run and evaluation-sample variation.
Bootstrap is conditional on the existing class strata and trained checkpoints;
it does not establish population-wide coverage or select a winning configuration.
The lambda5/beta.05 configuration is preselected from the previous manuscript.

PAIRING / ALIGNMENT:
When image IDs exist in a payload, rows are aligned by exact image ID.
Otherwise the original notebooks' unshuffled evaluation order is assumed and the
complete label sequence must exactly match the corresponding original manifest.
Identical class-label sequences alone do not independently prove image identity.
The audit records which alignment route was used. Rows are never truncated or
matched by label alone. Archived table checks detect inconsistent seed/model files;
archived values never replace newly computed results.

ATTACK:
Historical NB05 protocol: target 1=forget, 0=retain; five-fold StratifiedKFold,
shuffle=True, random_state=training seed. Identical folds for all models of a seed.
Six inputs: max confidence, top-two margin, entropy, true-class probability,
negative log true-class probability, correctness; probabilities clipped at 1e-8.
StandardScaler + LogisticRegression(lbfgs, max_iter=2000, class_weight=balanced).
Scaling and fitting occur inside training folds; AUC uses all out-of-fold scores.
This measures retain-versus-forget separability under the original audit protocol.
It is not a held-out nonmember attack or a standalone deletion certificate.
OOF scores, targets and fold indices are included for subsequent comparisons.

DISTANCES (paired images, eps=1e-8):
prob_l2_rms = sqrt(mean over samples AND classes of (p-q)^2), matching NB09.
mean_sample_l2 = mean of each sample's Euclidean probability-vector distance.
sym_kl = mean(0.5*(KL(p||q)+KL(q||p))).
prediction_agreement = fraction with matching argmax.
Raw feature shift is mean per-image Euclidean distance from NB03 baseline
features in the same coordinate dimensions. It is not representation alignment
or a cross-encoder similarity measure. Missing NB05 features are recorded as such.

FILES:
table1_test_utility_rdsi.csv: utility/RDSI means, seed SDs, four separate intervals.
test_paired_comparison_intervals.csv: paired test differences, including oracle.
split_metrics_by_seed.csv and per_class_metrics.csv: all four splits and classes.
forget_diagnostics_by_seed.csv / _summary.csv: accuracy, confidence, loss, F1.
attack_auc_by_seed.csv / _summary.csv: historical NB05 attack including oracle.
probability_distances_by_seed.csv / _summary.csv: distances for all method pairs.
feature_shift_by_seed.csv / _summary.csv: available per-image feature distances.
diagnostic_paired_seed_intervals.csv: paired forget/attack differences to oracle.
predictions_seed_*.npz: compact probabilities (original dtype), labels, IDs;
no images, full features, raw pickle payloads or checkpoint weights are included.
schema.json maps NPZ method keys to original names. NPZ files need no pickle.
original_split_*.csv, alignment_checks.json, archived_metric_checks.csv and
run_metadata.json retain provenance. analysis_source.py reproduces the calculation.

COMPLETED CONTROLS:
retain_retrain_rarece_025: fresh ImageNet initialisation, retain-only loss plus
RareCE .25; validation-selected epochs 13,6,30 for seeds 7,42,123.
control_anchor_full_encoder / control_anchor_retain_encoder:
paired centroid-source comparison at lambda5,beta.05,RareCE.25.
control_replay_no_anchor: matched beta.05/RareCE.25, lambda0; identical forward
schedule including rare-feature passes. All three paired arms use fixed epoch3.

training_source.py is the executed single cell. configuration.json, run_metadata.json,
training_validation_summary.csv, checkpoint_prediction_checks.json, centroid NPZs
and per-arm training/prediction files document the completed experiment.
verification.json records 2,652 independently checked scalar metrics, identical
legacy arrays, validation selection, source identity and all bootstrap arrays.
