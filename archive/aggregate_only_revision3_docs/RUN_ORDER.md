# Run order

For the revision audit, run `python revision3/recalculate_from_archived_results.py` or open the current NB13. This is all that was executed for the new reported calculations; no experiments were rerun.

The historical sequence is NB01 data and grouped partitions; NB02 baseline training; NB03 unlearning; NB04 differential utility; NB05 mitigation and attack diagnostics; NB06–NB07 external datasets; NB08 aggregation; NB09 retain-only retraining; NB10 deletion scenarios; NB11 component ablation; NB12 attack sensitivity. These notebooks need the original datasets, environment, and model outputs and may train models. Their full execution was outside this revision.

The active NB01 is the recovered fixed version that creates the validation partition. Existing split CSVs are under `data/ham10000_split_manifests/`; downstream notebooks reconstruct image paths when the dataset is attached.

Do not run `archive/revision2/NB13_rarece_control_and_component_analysis.ipynb` as a matched-control experiment. Its wrapper does not implement independent retain-only retraining. It is preserved to document the previous labelling error.
