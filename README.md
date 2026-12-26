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

## Update the live application

1. Upload every file and folder of this package to the `main` branch, keeping the `static` and `.streamlit` folders.
2. Delete the old `static/r21-*.bin` files.
3. Streamlit restarts by itself within a few minutes.

To run it on a computer, install the requirements with Python 3.12 and run `streamlit run app.py`. The loader checks the SHA-256 of the application before it opens.

## R2.1 evidence review

Samar Nasr Abdeldayem Abdelwadood

The review preserves the fitted parameters and adds a dry-mass label, a supply check for measured references, a reuse comparator, explicit ties and a separate sensitivity analysis. Dose is entered manually. No automatic conversion between composite and active mass is attempted. The sensitivity refit is reported for validation only.
