# IT Help-Desk Ticket Analysis — Advanced Edition
**HCL academic project | Python · Pandas · SQLite · SQL · Streamlit · Plotly · Matplotlib · Jupyter**

An end-to-end help-desk analytics prototype. This upgraded edition preserves the original data pipeline, SQLite star schema, seven SQL queries, KPI calculations, four static report charts and notebook, while adding a professional dark interactive dashboard.

> **Data integrity statement:** The included 1,200-ticket dataset is synthetic and reproducible. It is not HCL internal data, customer data, or evidence of HCL operating performance.

## Advanced dashboard
- Dark enterprise-style UI
- Interactive Plotly monthly, region, category and status charts
- Original Region, Category, Priority and Status filters retained
- Additional Agent and Created Date filters
- Executive KPI overview and generated observations
- Priority-based SLA monitoring
- Agent workload and completion-rate analysis
- Searchable ticket explorer and filtered CSV download

## Other project deliverables
- Reproducible synthetic data generator (fixed seed)
- Pandas cleaning with a row-impact quality log
- SQLite star schema with primary/foreign keys and CHECK constraints
- Seven SQL business queries and CSV outputs
- KPI JSON, agent performance summary, four PNG charts
- Jupyter notebook
- Synopsis, SRS, data dictionary, architecture, assumptions and test documentation

## Windows setup
Open the project folder in VS Code terminal. Use these commands:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python run_pipeline.py
python -m streamlit run app/streamlit_app.py
```

If you do not activate a virtual environment, use `python -m pip` and `python -m streamlit` as shown. Keep the terminal open while using the dashboard.

## Run tests
```powershell
python -m unittest discover -s tests -v
```

## Output files
- `data/raw/helpdesk_tickets.csv`
- `data/clean/helpdesk_tickets_clean.csv`
- `data/processed/helpdesk.db`
- `reports/data_quality_log.csv`
- `reports/kpis.json`
- `reports/agent_performance.csv`
- `reports/charts/`
- `outputs/sql/query_1.csv` through `query_7.csv`

## SLA assumptions
Priority targets are illustrative: Critical 4h, High 8h, Medium 24h, Low 48h. These are not HCL policy. SLA is measured only for completed tickets with a valid resolution duration. Unresolved-ticket SLA breach cannot be calculated from this dataset because it has no last-updated timestamp.

## Limitations
This is an academic prototype using synthetic data. It is not integrated with a live ticketing system. Agent metrics are descriptive and do not adjust for ticket complexity. The Advanced edition does not include machine-learning predictions.

## Suggested demo flow
1. Show Executive Overview and KPI cards.
2. Change Region and Priority filters; show the charts and metrics updating.
3. Open SLA & Backlog and explain the illustrative priority targets.
4. Open Agent Performance and discuss workload distribution carefully.
5. Search for a ticket in Ticket Explorer and download the filtered CSV.
