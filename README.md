# LiSorb-Cal

[Open the application](https://lisorb-cal-pnjgfhch2bxhwqsfnifhu8.streamlit.app/)

LiSorb-Cal estimates what a lithium sorbent will do in a given water and shows how far the estimate can be trusted. It uses models built from 7,946 literature records in 450 publications and covers 19 properties. Lithium uptake is the best supported one, with 4,251 records from 396 publications.

## Pages

* **Predict** takes the water, the test and the sorbent, and returns the prediction, the lithium available in the batch and a reliability label. One measured value from your own test can be saved to correct the model.
* **Compare two sorbents** shows two sorbents in the same water and says when the difference is too small to call.
* **Same-brine tests** shows the 25 published measurements that can be compared under the same conditions, with predictions made without the study shown.
* **How accurate is it?** gives the errors on publications the model had never seen, by water, test and sorbent family.
* **Guide** explains the steps, the limits and the terms.

## Limits

The model does not reliably order similar sorbents and should not be used to design columns. Test the final candidates side by side in your own water.

## R2.1 | Common lithium bounds

Figure 5b–c and SI Table S36 apply the same bounds to all four uptake methods. Across 303 publications the mean publication MAE was 8.33 mg/g without a measurement, 8.69 for reuse, 7.09 for the calibrated forest and 6.98 for the calibrated ensemble. The forest value is rounded from 7.094834746. The primary gain over reuse in lake-brine batch tests was 0.55 mg/g (95% interval 0.06 to 1.02). After excluding 23 flagged records and refitting, the gain was 0.31 (−0.17 to 0.78). The deployed models retain the original training cohort.

The subgroup display follows all 22 rows in Table S23. The prediction panel reports publication-weighted validation errors. The 19 predictors are unchanged.

Install requirements.txt and run streamlit run app.py. Offline use requires concatenating static/app-XX.bin in numerical order. Check the result against release.sha256. The online loader verifies individual segments and the assembled file.

Previous release: 566f53f6662eae21577c55cf7afb24bd0086db92
