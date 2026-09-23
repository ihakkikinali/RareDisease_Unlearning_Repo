#!/usr/bin/env python3
"""Rebuild and verify the CXR-LT analysis cohort and subject-level partitions.

The repository ships identifier-only files (dicom_id, subject_id, study_id,
partition, deletion role). Finding labels from MIMIC-CXR-JPG / CXR-LT are
credentialed PhysioNet data and are NOT redistributed here.

Without labels (identifier checks only):
    python revision3/rebuild_cxrlt_manifests.py

With your own credentialed CXR-LT label table (full reconstruction):
    python revision3/rebuild_cxrlt_manifests.py --labels /path/to/cxr_lt_labels.csv

The label table must contain a `dicom_id` column and the finding columns used
in the study (at minimum Hernia and Fibrosis). With labels, the script
reproduces the rare-correlated forget selection exactly, compares every
partition with the shipped files and, if --out is given, writes labelled
manifests to a local directory that must not be committed or redistributed.

The split rules are copied from the executed NB07 v7 protocol:
GroupShuffleSplit(test_size=0.30, random_state=42) by subject, then
GroupShuffleSplit(test_size=0.50, random_state=42) for validation/test, then
a subject-level rare-correlated forget set (10% of training subjects, up to
50% rare-positive subjects, at least 20 rare-positive subjects retained).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

REPO = Path(__file__).resolve().parents[1]
MAN = REPO / "data" / "cxrlt_subset_manifests"

SPLIT_SEED = 42
RARE_LABELS = ["Hernia", "Fibrosis"]
FINDINGS = [
    "Atelectasis", "Calcification of the Aorta", "Cardiomegaly", "Consolidation",
    "Edema", "Emphysema", "Enlarged Cardiomediastinum", "Fibrosis", "Fracture",
    "Hernia", "Infiltration", "Lung Lesion", "Lung Opacity", "Mass", "No Finding",
    "Nodule", "Pleural Effusion", "Pleural Other", "Pleural Thickening",
    "Pneumomediastinum", "Pneumonia", "Pneumoperitoneum", "Pneumothorax",
    "Subcutaneous Emphysema", "Support Devices", "Tortuous Aorta",
]
ID_COLS = ["dicom_id", "subject_id", "study_id"]

failures: list[str] = []


def check(cond: bool, msg: str) -> None:
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        failures.append(msg)


def ids(path: Path) -> set[str]:
    return set(pd.read_csv(path, dtype=str)["dicom_id"])


def make_rare_forget(df_train: pd.DataFrame, target_frac=0.10, rare_frac=0.50,
                     min_retain_rare_subjects=20, seed=SPLIT_SEED):
    """Verbatim logic of NB07 v7 `make_rare_forget` (subject level)."""
    rng = np.random.default_rng(seed)
    subj = df_train.groupby("subject_id")[RARE_LABELS].max().reset_index()
    rare_positive = subj[RARE_LABELS].sum(axis=1) > 0
    target_n = max(1, int(len(subj) * target_frac))
    rare_subj = subj.loc[rare_positive, "subject_id"].tolist()
    nonrare_subj = subj.loc[~rare_positive, "subject_id"].tolist()
    max_rare_forget = max(0, len(rare_subj) - min_retain_rare_subjects)
    n_rare = min(int(target_n * rare_frac), max_rare_forget)
    n_nonrare = target_n - n_rare
    forget = []
    if n_rare > 0:
        forget += rng.choice(rare_subj, size=n_rare, replace=False).tolist()
    if n_nonrare > 0:
        forget += rng.choice(nonrare_subj, size=min(n_nonrare, len(nonrare_subj)),
                             replace=False).tolist()
    forget = set(forget)
    in_f = df_train["subject_id"].isin(forget)
    return df_train[~in_f].reset_index(drop=True), df_train[in_f].reset_index(drop=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--labels", type=Path, help="your own credentialed CXR-LT label CSV")
    ap.add_argument("--out", type=Path,
                    help="optional local directory for labelled manifests (do not commit)")
    args = ap.parse_args()

    # Identifiers are read as int for subjects so that group ordering matches NB07.
    sel = pd.read_csv(MAN / "cxrlt_subset_manifest.csv",
                      dtype={"dicom_id": str, "subject_id": np.int64, "study_id": np.int64})
    excl = pd.read_csv(MAN / "cxrlt_image_integrity_exclusions.csv", dtype=str)
    summary = pd.read_csv(MAN / "cxrlt_split_summary.csv").set_index("partition")

    print("Identifier checks")
    check(len(sel) == 28643 and sel["dicom_id"].is_unique, "selected cohort: 28,643 unique images")
    check(sel["subject_id"].nunique() == 1919, "selected cohort: 1,919 subjects")
    df = sel.loc[~sel["dicom_id"].isin(set(excl["dicom_id"]))].reset_index(drop=True)
    check(len(df) == 28642, "analysed cohort after recorded exclusion: 28,642 images")

    gss1 = GroupShuffleSplit(n_splits=1, test_size=0.30, random_state=SPLIT_SEED)
    tr_idx, tmp_idx = next(gss1.split(df, groups=df["subject_id"]))
    df_train = df.iloc[tr_idx].reset_index(drop=True)
    df_tmp = df.iloc[tmp_idx].reset_index(drop=True)
    gss2 = GroupShuffleSplit(n_splits=1, test_size=0.50, random_state=SPLIT_SEED)
    val_rel, test_rel = next(gss2.split(df_tmp, groups=df_tmp["subject_id"]))
    df_val = df_tmp.iloc[val_rel].reset_index(drop=True)
    df_test = df_tmp.iloc[test_rel].reset_index(drop=True)

    shipped = {k: ids(MAN / f"cxrlt_split_{k}.csv")
               for k in ["train", "validation", "test", "retain", "forget"]}
    for name, part in [("train", df_train), ("validation", df_val), ("test", df_test)]:
        check(set(part["dicom_id"]) == shipped[name],
              f"{name}: rebuilt partition equals shipped file ({len(part)} images)")

    subj = {k: set(pd.read_csv(MAN / f"cxrlt_split_{k}.csv", dtype=str)["subject_id"])
            for k in shipped}
    for a, b in [("train", "validation"), ("train", "test"), ("validation", "test"),
                 ("retain", "forget")]:
        check(not (subj[a] & subj[b]) and not (shipped[a] & shipped[b]),
              f"{a} / {b}: zero shared subjects and images")
    check(shipped["retain"] | shipped["forget"] == shipped["train"],
          "retain + forget exactly cover train")

    if args.labels is None:
        print("\nNo --labels given: the rare-correlated forget selection uses Hernia/Fibrosis")
        print("labels and is verified only for disjointness and coverage above.")
    else:
        print("\nLabel-dependent reconstruction")
        lab = pd.read_csv(args.labels, dtype={"dicom_id": str})
        missing = [c for c in RARE_LABELS if c not in lab.columns]
        if "dicom_id" not in lab.columns or missing:
            print(f"Label file needs dicom_id and {RARE_LABELS}; missing: {missing}")
            return 2
        keep = ["dicom_id"] + [c for c in FINDINGS if c in lab.columns]
        lab = lab[keep].drop_duplicates("dicom_id")
        for c in keep[1:]:  # NB07: uncertain (-1) and missing -> 0
            lab[c] = (pd.to_numeric(lab[c], errors="coerce").fillna(0) > 0).astype(int)
        df_l = df.merge(lab, on="dicom_id", how="left", validate="one_to_one")
        check(df_l[RARE_LABELS].notna().all().all(), "every analysed image has labels")
        df_l[keep[1:]] = df_l[keep[1:]].fillna(0).astype(int)

        tr_l = df_l.iloc[tr_idx].reset_index(drop=True)
        tmp_l = df_l.iloc[tmp_idx].reset_index(drop=True)
        parts = {"train": tr_l, "validation": tmp_l.iloc[val_rel], "test": tmp_l.iloc[test_rel]}
        parts["retain"], parts["forget"] = make_rare_forget(tr_l)
        for name in ["retain", "forget"]:
            check(set(parts[name]["dicom_id"]) == shipped[name],
                  f"{name}: rebuilt partition equals shipped file ({len(parts[name])} images)")
        for name, part in [("analysis", df_l)] + list(parts.items()):
            ok = all(int(part[c].sum()) == int(summary.loc[name, f"{c.lower()}_positive"])
                     for c in RARE_LABELS)
            check(ok, f"{name}: Hernia/Fibrosis positives match cxrlt_split_summary.csv")

        if args.out:
            args.out.mkdir(parents=True, exist_ok=True)
            role = pd.Series("not_training", index=df_l["dicom_id"])
            role[list(shipped["retain"])] = "retain"
            role[list(shipped["forget"])] = "forget"
            part_of = {d: k for k in ["train", "validation", "test"] for d in shipped[k]}
            out = df_l.assign(partition=df_l["dicom_id"].map(part_of),
                              deletion_role=df_l["dicom_id"].map(role))
            out.to_csv(args.out / "cxrlt_analysis_manifest_labelled.csv", index=False)
            print(f"\nLabelled manifest written to {args.out} (local use only; do not redistribute).")

    print()
    if failures:
        print(f"{len(failures)} check(s) failed.")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
