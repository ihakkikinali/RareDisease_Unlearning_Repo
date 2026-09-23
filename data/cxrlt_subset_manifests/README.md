# CXR-LT cohort and partition files (identifiers only)

MIMIC-CXR-JPG and CXR-LT are credentialed PhysioNet resources. These files
contain **identifiers only** — `dicom_id`, `subject_id`, `study_id` — plus the
partition and deletion role of each image. Finding labels, source image paths
and images are not redistributed (see `../DATA_LICENSES.md`).

The selected subset contains 28,643 images from 1,919 de-identified subjects.
The executed run excluded one zero-byte image, so the analysed cohort contains
28,642 images from the same 1,919 subjects.

| File | Contents |
|---|---|
| `cxrlt_subset_manifest.csv` | Selected cohort identifiers, in the original row order |
| `cxrlt_analysis_manifest.csv` | Analysed cohort identifiers with `partition` and `deletion_role` |
| `cxrlt_image_integrity_exclusions.csv` | The recorded excluded image and reason |
| `cxrlt_split_train.csv` | 19,734 images; 1,343 subjects |
| `cxrlt_split_validation.csv` | 4,583 images; 288 subjects |
| `cxrlt_split_test.csv` | 4,325 images; 288 subjects |
| `cxrlt_split_retain.csv` | 17,462 images; 1,209 subjects |
| `cxrlt_split_forget.csv` | 2,272 images; 134 subjects |
| `cxrlt_split_summary.csv` | Aggregate image, subject and Hernia/Fibrosis positive counts |
| `cxrlt_overlap_audit.csv` | Zero shared subjects/images across evaluation partitions and retain/forget |
| `cxrlt_manifest_validation.json` | Reconstruction checks |
| `manifest_provenance.json` | Source hashes, released and removed columns |
| `historical_run_excerpt.txt` | Counts and exclusion from the executed-run log |

## Rebuilding and verifying

From the repository root:

    # identifier-level checks (no credentialed data needed)
    python revision3/rebuild_cxrlt_manifests.py

    # full reconstruction with your own credentialed CXR-LT label table
    python revision3/rebuild_cxrlt_manifests.py --labels <label_file.csv> --out local_outputs/cxrlt

Without labels the script regenerates train/validation/test from the executed
NB07 v7 grouping and RNG rules and checks them against these files, together
with all overlap and coverage checks. The rare-correlated forget selection uses
Hernia/Fibrosis labels, so with `--labels` it additionally reproduces
retain/forget exactly and checks every Hernia/Fibrosis count in
`cxrlt_split_summary.csv`. The label file needs a `dicom_id` column and the
finding columns (at least Hernia and Fibrosis). Output in `local_outputs/` is
git-ignored and must not be redistributed.

For image-level reproduction, use the credentialed source with
`notebooks/NB07_cxrlt_external_validation.ipynb`, which freezes the recorded
exclusion. The unmodified executed v7 notebook is in `archive/nb07_provenance/`.
