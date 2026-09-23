# Model and data scope

This repository supports research reproducibility of post-unlearning rare-class utility and deletion diagnostics. It is not a clinical decision-support system.

Included: aggregate results, HAM10000 image/lesion IDs and split labels, compact probabilities, out-of-fold attack scores, bootstrap distributions, training histories, centroid vectors and analysis source. For CXR-LT, only image/subject/study identifiers, partition and deletion-role assignments, the recorded image exclusion and aggregate counts are included.

Excluded: raw image pixels, CXR-LT / MIMIC-CXR finding labels and image paths (credentialed PhysioNet data), full per-image embeddings, large pickle objects, model weights, credentials and access tokens. Source-data access remains subject to each provider's conditions (`data/DATA_LICENSES.md`).

Retraining NB14 requires the original HAM10000 images and the checkpoints produced by NB02 and NB09.

RDSI describes rare-class versus overall utility loss and is interpreted alongside raw utility, probability distances, forget diagnostics and attack separability. The audit contains ordinary retraining, fresh retraining with RareCE 0.25, and paired full-data / retain-only encoder anchors with replay controls. A retain-only reference encoder changes the centroid construction; the updated student still starts from the full-data checkpoint. Neither near-zero RDSI nor near-chance retain–forget AUC alone establishes deletion equivalence.

Run metadata records the hardware and available package versions. Compact metrics and bootstrap arrays have been independently reproduced. GPU training was performed on Kaggle and is documented by the returned histories and predictions.
