"""Derive matched-control contrasts and classwise diagnostics from saved results."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

SRC = Path(__file__).resolve().parent / "verified_results"

def main():
    rows = []
    with np.load(SRC / "test_bootstrap_distributions.npz", allow_pickle=False) as data:
        methods, metrics = data["methods"].tolist(), data["metrics"].tolist()
        point = data["values_by_seed"]
        pairs = [
            ("control_anchor_full_encoder", "retain_retrain_rarece_025"),
            ("anchor_lam5_b0p05", "retain_retrain_rarece_025"),
            ("control_anchor_retain_encoder", "retain_retrain_rarece_025"),
            ("control_anchor_full_encoder", "anchor_lam5_b0p05"),
        ]
        for method, comparator in pairs:
            i, j = methods.index(method), methods.index(comparator)
            for scheme in data.files:
                if scheme in {"methods", "metrics", "seeds", "values_by_seed"}:
                    continue
                draws = data[scheme][:, i, :] - data[scheme][:, j, :]
                bounds = np.quantile(
                    draws, [.025, .975], axis=0,
                    method="inverted_cdf" if scheme == "paired_seed_exact" else "linear"
                )
                for k, metric in enumerate(metrics):
                    differences = point[i, :, k] - point[j, :, k]
                    rows.append(dict(
                        method=method, comparator=comparator, metric=metric,
                        difference_method_minus_comparator=float(differences.mean()),
                        paired_seed_sd=float(differences.std(ddof=1)),
                        ci_scheme=scheme, ci_low=float(bounds[0, k]),
                        ci_high=float(bounds[1, k]), n_resamples=len(draws)
                    ))
    contrasts = pd.DataFrame(rows)
    contrasts.to_csv(SRC / "matched_retraining_comparisons.csv", index=False)
    classes = pd.read_csv(SRC / "per_class_metrics.csv")
    subset = classes[
        classes.split.eq("test")
        & classes.method.isin(["retain_retrain_oracle", "retain_retrain_rarece_025"])
        & classes["class"].isin(["df", "vasc"])
    ]
    summary = subset.groupby(["method", "class"])[["f1", "recall", "precision"]].agg(["mean", "std"])
    summary.columns = ["_".join(x) for x in summary.columns]
    summary.reset_index().to_csv(SRC / "rarece_classwise_summary.csv", index=False)
    budgets = []
    for seed in [7, 42, 123]:
        history = pd.read_csv(SRC / f"seed{seed}_retain_retrain_rarece_025_training.csv")
        best = history.loc[history.validation_macro_f1.idxmax()]
        budgets.append(dict(
            seed=seed, epochs_run=int(history.epoch.max()),
            selected_epoch=int(best.epoch),
            selected_validation_macro_f1=float(best.validation_macro_f1),
            budget_epochs=30, patience_epochs=7,
            termination="epoch_budget" if len(history) == 30 else "early_stopping",
            selected_checkpoint_at_budget=bool(best.epoch == 30),
        ))
    pd.DataFrame(budgets).to_csv(SRC / "training_budget_summary.csv", index=False)
    print(json.dumps({"matched_contrast_rows": len(contrasts),
                      "classwise_rows": len(summary), "training_budgets": budgets}, indent=2))

if __name__ == "__main__":
    main()
