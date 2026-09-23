# Model and data safety card

## Intended use

This repository is intended for research reproducibility of a healthcare AI model-maintenance and post-erasure safety audit.

## Not intended for

- clinical deployment;
- patient-facing decision support;
- diagnosis, triage, treatment recommendation, or medical-device use;
- evaluation of any individual patient.

## Data included

The repository does not include raw medical images, protected health information, private datasets, credentials, or access tokens. Only derived, aggregate, or reproducibility-oriented files are included.

## Model artifacts

Trained model weights/checkpoints and serialized model/result objects are intentionally excluded. This includes `.pt`, `.pth`, `.ckpt`, `.pkl`, and `.pickle` files. Users who need model artifacts should reproduce them from the notebooks using the original datasets and their own compute environment.

## Extended outputs

Additional extended analyses are distributed as lightweight CSV outputs only: mitigation-to-oracle distances, forget-set confidence diagnostics, utility-band summaries, and retain-only-reference tables. These files contain aggregate or prediction-derived statistics rather than raw patient data or model parameters.

## Reproducibility note

Results depend on dataset availability, local environment, hardware, random seeds, and preprocessing. The notebooks record the intended run order and output mapping.

## Reporting safety

The study evaluates rare-class harm after model unlearning. Its results should be interpreted as a safety-audit framework for research and governance, not as evidence that any model is safe for clinical use.

## Revision 3 interpretation

Neither near-zero RDSI nor near-chance retain–forget separability certifies erasure. The anchor reference depends on a pre-deletion encoder. Matched RareCE retraining and a retain-only-encoder anchor comparison are absent. The reference's substantially lower forget accuracy limits any favourable deletion interpretation of mitigation. The old NB13 control label is invalid and documented as such.
