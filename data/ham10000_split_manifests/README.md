# Recovered fixed HAM10000 partitions

These existing split files were recovered from `p1-nb01-output(1).zip` in the earlier work. They match the manuscript's 6380 train / 1621 validation / 2014 test images and 5733 retain / 647 forget images in the primary scenario. Pairwise train/validation/test lesion intersections are zero.

The CSVs keep image IDs, lesion IDs, class codes, labels, and localisation where present. Historical machine-specific paths and unnecessary metadata are omitted; no image bytes are included. The split and scenario selections were not regenerated or changed. The copied manifest retains the generator's nominal target, while `actual_forget_lesions` records the realised class-balanced count of 210.
