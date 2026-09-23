# Data terms

The MIT licence in the repository root covers the code only. Files derived from
the source datasets remain subject to those datasets' own terms.

## HAM10000 (`data/ham10000_split_manifests/`, compact predictions)

The split manifests contain HAM10000 image identifiers, lesion identifiers,
diagnosis codes and localisation. HAM10000 is distributed through the Harvard
Dataverse and the ISIC Archive under a Creative Commons non-commercial licence;
see the Dataverse record (doi:10.7910/DVN/DBW86T) for the exact terms. Any reuse
of these files must follow those terms and cite:

Tschandl, P., Rosendahl, C., Kittler, H. The HAM10000 dataset, a large collection
of multi-source dermatoscopic images of common pigmented skin lesions.
Scientific Data 5, 180161 (2018). https://doi.org/10.1038/sdata.2018.161

No HAM10000 images are included.

## CXR-LT / MIMIC-CXR-JPG (`data/cxrlt_subset_manifests/`)

MIMIC-CXR-JPG and CXR-LT are credentialed PhysioNet resources that require a
signed data use agreement. This repository contains **identifiers only**
(`dicom_id`, `subject_id`, `study_id`), the partition and retain/forget role of
each image, the recorded integrity exclusion, and aggregate counts.

Finding labels, image paths and images are **not** included. To rebuild a
labelled manifest, obtain credentialed access, download the CXR-LT label table
yourself and run:

    python revision3/rebuild_cxrlt_manifests.py --labels <your_label_file.csv> --out local_outputs/cxrlt

Files written to `local_outputs/` are ignored by git and must not be
redistributed.

Johnson, A.E.W. et al. MIMIC-CXR-JPG, a large publicly available database of
labeled chest radiographs. arXiv:1901.07042 (2019).

## ChestX-ray14

Only aggregate results are included (`results/chestx14_*`). No images,
identifiers or labels are redistributed.
