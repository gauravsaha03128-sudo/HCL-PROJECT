# Testing and Submission Checklist

## Test cases
| Test ID | Test | Expected result |
|---|---|---|
| TC01 | Run `python run_pipeline.py` | All pipeline stages complete |
| TC02 | Inspect cleaned CSV | Unique ticket IDs; normalized labels |
| TC03 | Inspect data quality log | Issue, rule, and affected-row count present |
| TC04 | Open SQLite database | Fact and dimension tables exist |
| TC05 | Inspect `outputs/sql/` | Seven query result CSV files exist |
| TC06 | Inspect `reports/charts/` | Four PNG charts exist |
| TC07 | Run Streamlit app | Dashboard loads and displays KPIs/charts |
| TC08 | Change sidebar filters | KPI values and charts update |
| TC09 | Download filtered data | CSV download is available |

## Before uploading
- [ ] Run the pipeline successfully on your own computer.
- [ ] Open the dashboard and test each filter.
- [ ] Read and understand each source file.
- [ ] Replace the student details in the report if required by your institute.
- [ ] Keep the synthetic-data disclosure in the report.
- [ ] Do not claim this project uses HCL internal data or is deployed in HCL systems.
- [ ] Upload the project folder to your approved HCL submission portal or GitHub repository.

## Advanced edition checks
- [ ] Check that all five dashboard tabs/sections load.
- [ ] Change the date range and each sidebar filter; confirm metrics update.
- [ ] Review SLA assumptions before explaining the results.
- [ ] Test agent workload table and ticket CSV download.
- [ ] Run `python -m unittest discover -s tests -v`.
