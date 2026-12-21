# LiSorb-Cal R2

[Open the public application](https://lisorb-cal-pnjgfhch2bxhwqsfnifhu8.streamlit.app/)

A research tool for comparing lithium sorbent measurements and estimating outcomes under specified conditions. The R2 release fits the R1 analysis cohorts. The 19 outcomes have 13,474 memberships across 6,402 distinct source rows. The uptake cohort contains 4,254 pooled records from 397 publications.

## Reading the results

* **Matched brines** shows observed uptake and predictions made with the publication held out. The screen has 31 distinct records in eight sets. Check pretreatment, pH history, operating conditions and mass basis before comparing materials.
* **Held-out studies** shows the R1 grouped evaluation. For 303 eligible publications, mean publication-level absolute error in mg/g was 9.13 for reusing one measurement, 7.14 for a calibrated forest and 7.11 for a calibrated ensemble. In the lake-brine batch subset the gain over reusing a measurement remained uncertain.
* **Estimate** uses models refitted to the entire eligible cohort for the selected outcome. Save one measured reference at its own conditions before entering a new series under the same protocol. A shared correction preserves material order. Reset the reference when changing protocols.
* **Model record** gives the model checksum, weights and correction parameters. The app does not provide individual prediction intervals or cross-property calibration. Use direct testing to select sorbents and assess column breakthrough.

## Running the app

Use Python 3.12 in an isolated environment. Install dependencies with `python -m pip install -r requirements.txt` and run `python -m streamlit run app.py`. The 23 binary segments in `static/` concatenate in numerical order to the original standalone HTML. The loader requests the static files in parallel. An immutable mirror of the same files on GitHub serves as a fallback if a request fails. No user inputs are sent to the mirror. The browser verifies the reassembled SHA-256 against `release.sha256` before rendering. The browser verifies the selected model. No external model service is required.

For a numerical check, select E213 low Fe. Row 970 has measured uptake 31.00 mg/g, an R1 held-out ensemble estimate of 22.32 and an R2 full-data estimate of 23.46. Only the held-out prediction measures transfer.

[Pre-R2 version](https://github.com/Samarnasr99/lisorb-cal/tree/508af76297fe0a8ca3ccc0b87b0c4f9c92154154) · [Backup branch](https://github.com/Samarnasr99/lisorb-cal/tree/backup/pre-r2-508af76)
