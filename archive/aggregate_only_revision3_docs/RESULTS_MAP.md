# Revised manuscript-to-results map

All numbers derive from existing outputs. No missing quantity has been imputed. Paths are relative to the repository.

| Manuscript item | Authoritative files |
|---|---|
| Table 1, Figure 2 | `revision3/derived/table1_recalculated.csv`; `revision3/derived/rdsi_per_seed_recalculated.csv` |
| Table 2 | `revision3/derived/table2_distances_with_availability.csv` |
| Table 3 | `results/analysis/utility_band_screen_three_seed.csv`; added retraining row from revised Table 1 |
| Table 4 | `results/analysis/forget_set_diagnostics_by_seed.csv`; `results/mitigation_mia_summary.csv`; `revision3/derived/retain_only_forget_metrics_by_seed.csv` |
| Tables 5–6 | `results/mia_unlearning_summary.csv`; `results/table_mia_attack_sensitivity_nb03_summary.csv` |
| Table 7, Figure 4 | `results/mitigation_lambda_summary.csv`; `results/mitigation_mia_summary.csv` |
| Table 8 | `results/table_nb11_anchor_ablation_by_seed_with_mia_clean.csv` |
| Table 9 | `results/table_nb10_by_seed_clean.csv`; `data/ham10000_split_manifests/forget_scenario_summary.csv` |
| Table 10 | `results/chestx14_rdsi.csv`; `results/cxrlt_rdsi.csv` |
| Supplement S1–S2 | `revision3/derived/rdsi_per_seed_recalculated.csv`; `revision3/derived/forget_accuracy_comparison_by_seed.csv` |
| Supplement S3–S5 | `revision3/derived/ham10000_split_counts.csv`; `revision3/derived/ham10000_split_overlap_audit.csv`; scenario manifest |
| Invalid legacy NB13 labels | `revision3/derived/nb13_control_provenance.csv`; `archive/revision2/` |

Older summaries remain unchanged for provenance. Where labels or aggregation differ, `revision3/derived/` takes precedence. The reference interval is a seed bootstrap, not an evaluation-image bootstrap; N/R cells denote unavailable evidence.
