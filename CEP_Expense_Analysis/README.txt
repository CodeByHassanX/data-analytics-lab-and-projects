SE-408L CEA/CEP package - Expense Analysis

report/    Final report (.docx) and data_quality_log.md
notebook/  CEA_report_cells.ipynb  - the 26 code cells shown as screenshots in the report (outputs already saved inside;
           run again with my_expenses.csv next to it). my_expenses.csv is the raw dataset.
code/      ea_analysis.py / .ipynb : full pipeline (clean + Task 1-5, writes tables, figures, results.json)
           make_code_images.py     : runs the 26 cells and makes the code+output images (and the notebook)
           build_report.py         : builds the Word report from the results and images
           clean_data.py           : first-pass cleaning script
           assets/                 : logo and your Excel dashboard / PivotTable screenshots
data/      raw/my_expenses.csv (unchanged), cleaned/ expenses_clean.csv, daily_totals.csv, commute_trips.csv
results/   q1/q2/q3 tables, results.json, figures/ (pipeline charts) and figures/code/ (the 26 code+output images)

Re-run:  python code/ea_analysis.py data/raw/my_expenses.csv outputs
         python code/make_code_images.py outputs      (needs my_expenses.csv one folder above outputs)
         python code/build_report.py outputs report.docx

Completion note: Task 3 small-sample inference is qualified by report/Sampling_Validation.pdf. Read this with the original report. All ledger rows remain explicitly Estimated; no real expense records were invented.
Run code/validate_sampling.py to reproduce the supplementary randomization test.
