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

## R2.1 full rerun

All 22 Table S23 groups are shown under **How accurate is it?** for lithium uptake. Record MAE weights each observation equally. Publication MAE gives each publication equal weight. The prediction panel shows the latter for the relevant validation subgroup. Values describe historical prediction errors across held-out publications.

The 383 batch observations on other real feeds include 197 produced-water observations and 31 other process or waste-water observations. The cohort includes 1,417 batch observations without an equilibrium classification. Table S27 limits direct reuse to the available supply. Table S36 additionally excludes 23 inventory flags and applies common bounds in its bounded refit comparison. The public predictors retain the primary fitted models. All 19 model binaries matched the rerun. No public user input is needed for these summaries.

## Run and verify

Use Python 3.12 and install requirements.txt in a separate environment. Run `streamlit run app.py`. To open offline, concatenate the 23 static/app-XX.bin segments in ascending order as LiSorb-Cal.html and compare the SHA-256 digest to release.sha256. The online loader verifies each segment and the assembled document. Its fallback is pinned to the corresponding Git commit.

The prior evidence review snapshot is preserved at commit 4c7c62eff197f725416204272e262fbe4bd9b7b5.
