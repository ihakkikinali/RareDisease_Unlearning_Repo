# These files are not a matched retraining control

The old NB13 wrapper invokes `train_anchor_mitigation_for_seed(seed)` and subsequently changes method labels and sets `anchor_lambda=0`. Those assignments do not disable the original sweep settings or independently initialise a retain-only + RareCE model.

The CSV bytes are preserved for provenance. Do not interpret `retain_only_rarece_summary.csv` or its method field as evidence of the requested matched control. The actual settings remain in `config_name`, `lambda`, `forget_beta`, and `rare_ce_weight`. See `revision3/derived/nb13_control_provenance.csv` and manuscript Section 4.12.
