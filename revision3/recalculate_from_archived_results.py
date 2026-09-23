#!/usr/bin/env python3
"""Revision 3: deterministic arithmetic on archived CSVs, without model execution.

No images, checkpoints, model inference, training, or attack fitting are used.
Run from any directory: python revision3/recalculate_from_archived_results.py
"""
from pathlib import Path
from itertools import product, combinations
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'results'
OUT = ROOT / 'revision3' / 'derived'
OUT.mkdir(parents=True, exist_ok=True)
RARE = ['df', 'vasc']
SEEDS = [7, 42, 123]
EPS = 1e-6

def read(name):
    return pd.read_csv(RESULTS / name)

def exact_seed_bootstrap(values):
    """Percentiles of the finite empirical bootstrap distribution (inverse CDF).

All 3**3 ordered resamples are enumerated. Each baseline/comparator seed pair
remains together. This describes only variation across the three stored runs,
conditional on the fixed evaluation split. It is not an image/lesion bootstrap.
"""
    v = np.asarray(values, dtype=float)
    assert len(v) == 3 and np.isfinite(v).all()
    means = np.array([v[list(idx)].mean() for idx in product(range(3), repeat=3)])
    return np.quantile(means, [0.025, 0.975], method='inverted_cdf')

long = read('multiseed_unlearning_long_metrics.csv').query("split == 'test'")
oracle = read('analysis/retain_retrain_oracle_per_class_all_seeds.csv').query("split == 'test'").copy()
oracle['algorithm'] = 'retain_retrain'
all_test = pd.concat([long, oracle], ignore_index=True)
baseline = long.query("algorithm == '0_baseline'").set_index(['seed', 'class'])
rows = []
for algorithm, group in all_test.groupby('algorithm', sort=True):
    assert sorted(group.seed.unique().tolist()) == SEEDS
    for seed, after in group.groupby('seed', sort=True):
        before = baseline.loc[seed]
        after = after.set_index('class').loc[before.index]
        assert int(after.support.sum()) == 2014
        assert int(after.loc[RARE, 'support'].sum()) == 56
        rec = dict(algorithm=algorithm, seed=int(seed))
        for metric in ['f1', 'auprc']:
            overall_before = float(before[metric].mean())
            overall_after = float(after[metric].mean())
            rare_before = float(before.loc[RARE, metric].mean())
            rare_after = float(after.loc[RARE, metric].mean())
            overall_loss = overall_before - overall_after
            rec[f'overall_{metric}_before'] = overall_before
            rec[f'overall_{metric}_after'] = overall_after
            rec[f'rare_{metric}_before'] = rare_before
            rec[f'rare_{metric}_after'] = rare_after
            rec[f'rdsi_{metric}'] = rare_before - rare_after - overall_loss
            rec[f'rdsi_rel_{metric}'] = float(((before.loc[RARE, metric] - after.loc[RARE, metric]) / (before.loc[RARE, metric] + EPS)).mean() - overall_loss / (overall_before + EPS))
        rows.append(rec)
per_seed = pd.DataFrame(rows)
per_seed.to_csv(OUT / 'rdsi_per_seed_recalculated.csv', index=False)
summary_rows = []
for algorithm, group in per_seed.groupby('algorithm', sort=True):
    lo, hi = exact_seed_bootstrap(group.rdsi_f1.values)
    rec = dict(algorithm=algorithm, n_seeds=3, bootstrap_unit='paired training seed', bootstrap_resamples=27, bootstrap_quantile='inverse empirical CDF', rdsi_f1_ci_low=float(lo), rdsi_f1_ci_high=float(hi))
    for metric in ['rdsi_f1', 'rdsi_rel_f1', 'rdsi_auprc', 'overall_f1_after', 'rare_f1_after']:
        rec[metric + '_mean'] = float(group[metric].mean())
        rec[metric + '_sd'] = float(group[metric].std(ddof=1))
    summary_rows.append(rec)
summary = pd.DataFrame(summary_rows)
summary.to_csv(OUT / 'table1_recalculated.csv', index=False)

oracle_split = read('analysis/retain_retrain_oracle_split_metrics_all_seeds.csv')
oracle_forget = oracle_split.query("split == 'forget'").copy().sort_values('seed')
oracle_forget['forget_samples'] = 647
oracle_forget.to_csv(OUT / 'retain_only_forget_metrics_by_seed.csv', index=False)
mit_forget = read('analysis/forget_set_diagnostics_by_seed.csv')
gap = mit_forget.merge(oracle_forget[['seed', 'accuracy']], on='seed', validate='many_to_one')
gap['accuracy_gap_to_retain_retrain'] = gap.forget_accuracy - gap.accuracy
gap.rename(columns={'accuracy': 'retain_retrain_forget_accuracy'}).to_csv(OUT / 'forget_accuracy_comparison_by_seed.csv', index=False)

# Exact distances are unavailable for many baseline comparisons; do not infer
# them by subtracting distances to a third model.
dist = read('analysis/distance_to_retain_retrain_oracle_by_seed.csv').query("split == 'test'").copy()
md = read('analysis/mitigation_to_oracle_by_seed.csv').rename(columns={'model':'algorithm', 'prob_L2_to_oracle':'prob_l2', 'symmetric_KL_to_oracle':'sym_kl', 'prediction_agreement':'pred_agreement'})
dist = pd.concat([dist[['seed','algorithm','prob_l2','sym_kl','pred_agreement']], md[['seed','algorithm','prob_l2','sym_kl','pred_agreement']]], ignore_index=True)
dist['prob_l2_to_baseline'] = np.nan
dist['baseline_distance_status'] = 'not available in archived outputs'
base_dist = dist.query("algorithm == '0_baseline'").copy()
dist.loc[dist.algorithm == '0_baseline', 'prob_l2_to_baseline'] = 0.0
dist.loc[dist.algorithm == '0_baseline', 'baseline_distance_status'] = 'identity'
ref_dist = base_dist.copy()
ref_dist['algorithm'] = 'retain_retrain'
ref_dist['prob_l2_to_baseline'] = ref_dist.prob_l2
ref_dist['prob_l2'] = 0.0
ref_dist['sym_kl'] = 0.0
ref_dist['pred_agreement'] = 1.0
ref_dist['baseline_distance_status'] = 'symmetry of archived baseline-reference L2'
dist = pd.concat([dist, ref_dist], ignore_index=True)
dist.to_csv(OUT / 'table2_distances_with_availability.csv', index=False)

split_dir = ROOT / 'data' / 'ham10000_split_manifests'
split_names = ['train','val','test','retain_rare_corr','forget_rare_corr']
splits = {s: pd.read_csv(split_dir / f'split_{s}.csv') for s in split_names}
split_counts = []
for name, d in splits.items():
    split_counts.append(dict(split=name, n_images=len(d), n_lesions=d.lesion_id.nunique(), n_df=int((d.dx=='df').sum()), n_vasc=int((d.dx=='vasc').sum())))
pd.DataFrame(split_counts).to_csv(OUT / 'ham10000_split_counts.csv', index=False)
overlaps = []
for a, b in list(combinations(['train','val','test'], 2)) + [('retain_rare_corr','forget_rare_corr')]:
    lesion_overlap = len(set(splits[a].lesion_id) & set(splits[b].lesion_id))
    image_overlap = len(set(splits[a].image_id) & set(splits[b].image_id))
    assert lesion_overlap == image_overlap == 0
    overlaps.append(dict(split_a=a,split_b=b,lesion_overlap=lesion_overlap,image_overlap=image_overlap))
assert set(splits['retain_rare_corr'].image_id) | set(splits['forget_rare_corr'].image_id) == set(splits['train'].image_id)
pd.DataFrame(overlaps).to_csv(OUT / 'ham10000_split_overlap_audit.csv', index=False)

# Keep the original misleading export labels visible in a provenance table.
old_path = ROOT / 'archive' / 'revision2_mislabelled_control_outputs' / 'retain_only_rarece_summary.csv'
nb13 = pd.read_csv(old_path)
cols = [c for c in ['seed','config_name','lambda','forget_beta','rare_ce_weight','method','anchor_lambda'] if c in nb13]
nb13_audit = nb13[cols].copy()
nb13_audit['independent_retain_only_retraining'] = False
nb13_audit['reason'] = 'wrapper calls original mitigation sweep from full-data baseline and relabels output'
nb13_audit.to_csv(OUT / 'nb13_control_provenance.csv', index=False)

info = {
  'new_model_training': False, 'new_model_inference': False, 'new_attack_fitting': False,
  'calculations': 'arithmetic, exact seed resampling and metadata audit of existing outputs',
  'oracle_rdsi': summary.query("algorithm == 'retain_retrain'").iloc[0].to_dict(),
  'oracle_forget_accuracy_mean': float(oracle_forget.accuracy.mean()),
  'oracle_forget_accuracy_sd': float(oracle_forget.accuracy.std(ddof=1)),
  'oracle_forget_macro_f1_mean': float(oracle_forget.macro_f1.mean()),
  'oracle_forget_macro_f1_sd': float(oracle_forget.macro_f1.std(ddof=1)),
  'oracle_forget_correct_counts': {str(int(r.seed)): int(round(r.accuracy*647)) for r in oracle_forget.itertuples()},
  'selected_snapshot_accuracy_gap_mean': float(gap.query("model == 'anchor_lam5_b0p05'").accuracy_gap_to_retain_retrain.mean()),
  'unavailable': ['retain-only encoder anchor experiment','independent retain-only retraining with RareCE weight 0.25','retain-only forget-set mean confidence and true-class confidence','retain-only retain-forget attack AUC','sample-level paired probabilities for missing baseline-distance cells','joint image/lesion bootstrap for retain-only RDSI'],
}
(OUT / 'audit_summary.json').write_text(json.dumps(info, indent=2, ensure_ascii=False) + '\n')
print('Recomputed archived-result summaries:', OUT)
print('Reference F1-RDSI: %.6f (seed SD %.6f); seed-bootstrap interval [%.6f, %.6f]' % tuple(info['oracle_rdsi'][k] for k in ['rdsi_f1_mean','rdsi_f1_sd','rdsi_f1_ci_low','rdsi_f1_ci_high']))
print('Reference forget accuracy: %.6f (seed SD %.6f)' % (info['oracle_forget_accuracy_mean'],info['oracle_forget_accuracy_sd']))
print('All recovered train/validation/test lesion overlap checks: zero')
