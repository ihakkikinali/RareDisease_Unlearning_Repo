# Current manuscript-to-results map

Paths are relative to this repository. `V` below means `revision3/verified_results/`. Current prediction-level values take precedence over older aggregate exports for matching models and splits.

| Manuscript item | Current source |
|---|---|
| Table 1 and Figure 2 | `V/table1_test_utility_rdsi.csv`, `V/test_bootstrap_intervals.csv` |
| Table 2: uniform probability distances | `V/probability_distances_by_seed.csv`, `V/probability_distances_summary.csv` |
| Table 3: utility-band screen | `V/split_metrics_summary.csv`, with the stated baseline-relative threshold |
| Table 4: same-image forget diagnostics | `V/forget_diagnostics_summary.csv`, `V/attack_auc_summary.csv` |
| Table 5 and Figure 3 | `V/attack_auc_summary.csv`, `V/feature_shift_summary.csv` |
| Table 6: attack sensitivity | `results/table_mia_attack_sensitivity_nb03_summary.csv` |
| Table 7 and Figure 4: primary mitigation sweep | `V/rdsi_all_metrics_verified.csv`, `V/split_metrics_summary.csv`, `V/attack_auc_summary.csv` |
| Table 8: independent component ablation | `results/table_nb11_anchor_ablation_by_seed_with_mia_clean.csv` |
| Table 9: independent deletion scenarios | `results/table_nb10_by_seed_clean.csv`, `data/ham10000_split_manifests/forget_scenario_summary.csv` |
| Table 10 and external-validation figure | `results/chestx14_rdsi.csv`, `results/cxrlt_rdsi.csv` |
| Supplement Tables S1–S2 | `V/rdsi_by_seed.csv`, `V/forget_diagnostics_by_seed.csv`, `V/diagnostic_paired_seed_intervals.csv` |
| Supplement Tables S3–S5 | Recovered split/scenario manifests and `revision3/derived/ham10000_split_overlap_audit.csv` |
| Supplement Table S6 | `V/test_bootstrap_intervals.csv`, `V/test_bootstrap_distributions.npz` |
| Table 11: completed matched controls | V/split_metrics_by_seed.csv, V/rdsi_by_seed.csv, V/attack_auc_by_seed.csv |
| Supplement Table S7 | V/training_validation_summary.csv and seed-specific training histories |
| Supplement Table S8 | V/forget_diagnostics_by_seed.csv |
| Supplement Table S9 | V/targeted_control_test_comparisons.csv, V/test_paired_comparison_intervals.csv |
| Supplement Table S10 | V/probability_distances_by_seed.csv |

`V/predictions_seed_*.npz` contains compact probabilities, IDs, labels and OOF scores. `V/schema.json` maps model keys. `V/alignment_checks.json`, `V/input_inventory.json`, and `V/archived_metric_checks.csv` preserve pairing and input provenance. `V/verification.json` records the independent numerical check.

The primary lesion interval holds the three trained seeds fixed. Seed-only and joint seed–lesion intervals are reported separately. The same paired draws are used for all methods. The independent NB10/NB11 experiments retain their own experimental identities; their results are not substituted for the primary NB03/NB05 sweep.

Additional reporting checks: Supplementary Table S9 and Section 4.12 also use V/matched_retraining_comparisons.csv. Table S11 uses V/rarece_classwise_summary.csv; Table S7 and the epoch-cap statement use V/training_budget_summary.csv. Supplementary Table S12 and the CXR-LT cohort description use `data/cxrlt_subset_manifests/cxrlt_split_summary.csv` and the identifier-only partition files, verified by `revision3/rebuild_cxrlt_manifests.py`.
