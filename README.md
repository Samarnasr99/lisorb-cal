# LiSorb-Cal R2.1

[Open the public application](https://lisorb-cal-pnjgfhch2bxhwqsfnifhu8.streamlit.app/)

A research tool for comparing lithium sorbent measurements and estimating outcomes under specified conditions. The R2.1 release fits the R1.1 analysis cohorts. The 19 outcomes have 13,462 memberships across 6,399 distinct source rows. The uptake cohort contains 4,251 pooled records from 396 publications.

## Reading the results

* **Matched brines** shows observed uptake and predictions made with the publication held out. The screen has 25 distinct records in five sets. Check pretreatment, pH history, operating conditions and mass basis before comparing materials.
* **Held-out studies** shows the R1.1 grouped evaluation. For 303 eligible publications, calibration improved mean publication MAE by 2.00 mg/g relative to direct reuse. The exploratory lake batch estimate was 0.77 mg/g. Comparisons restricted to the same named feed and material remain uncertain.
* **Estimate** uses models refitted to the entire eligible cohort for the selected outcome. Save one measured reference at its own conditions before entering a new series under the same protocol. A shared correction preserves material order. Reset the reference when changing protocols.
* **Model record** gives the model checksum, weights and correction parameters. The app does not provide individual prediction intervals or cross-property calibration. Use direct testing to select sorbents and assess column breakthrough.

## Source review

Workbook V13.6 corrects active doses, resolves hourly rate bases and retains source conflicts as documented exclusions. The earlier version remains at commit 32afbb5e6dcba2f3c44e02fe14ce9dcafa62c811.

Run with Python 3.12 and the listed dependencies using `streamlit run app.py` from the repository root. Include the static directory and Streamlit configuration. The loader checks the combined SHA-256 before rendering.
