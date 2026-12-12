<<<<<<< HEAD
# Job Board Application Analytics
Anonymous interview work sample | July–September 2026

## Run
Python 3.10+ recommended. From this folder:

```sh
python -m pip install -r requirements.txt
python analysis.py
```

The script reads the original synthetic CSV in `data/` and regenerates all CSV tables and the chart in `output/`. To capture console results again: `python analysis.py > output/analysis_output.txt`.

## Method
- Remove exact duplicate records, verify unique application IDs, normalize work-mode labels, retain missing sources as Unknown (not a marketing channel). No imputation of outcomes or reply times.
- Q1: hires / all applications in each source or source-role group × 100. Unknown is shown for reconciliation, excluded from channel winners. A missing group is not a zero rate. Counts are provided alongside rates.
- Q2: compare all four steps against zero to three steps, using shortlisted / all applications in each group. Difference in percentage points and relative rate are descriptive.
- Q3: paid means stipend > 0; unpaid means stipend = 0. Median and mean use only observed replies; no-reply share uses all applications. Blank reply times are not zero days. No observation cutoff is supplied, so time-to-event analysis is not justified.
- Optional Newcombe 95% intervals quantify binomial sampling uncertainty under independent applications; repeated applicants or employers cannot be identified, so intervals are illustrative, not definitive.
- All 1,200 unique rows are retained. Assertions validate dates, step bounds, stipend, reply days, outcome labels and funnel ordering. No external data used.

## Deliverables
`report.pdf` contains the results, one chart, methods and manager note. `manager_note.md` is the standalone note. `output/` contains the cleaned data, full tables, chart and execution output.

## Tool disclosure
ChatGPT generated the Python analysis, report, chart and draft management note from the supplied synthetic CSV. The script was executed and outputs checked against the dataset in the assistant environment. No applicant-authored modifications are claimed. Before submission, review the code, reproduce the outputs and document any changes you personally make.
=======
# Job_Board_Analytics_Assessment
>>>>>>> 79c38104e2c061ef66b6e040e34abc232e3ba809
