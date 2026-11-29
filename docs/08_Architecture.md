# System Architecture

```text
Synthetic CSV generator
        |
        v
Raw CSV data ---> Pandas cleaning ---> Clean CSV + quality log
                                      |
                                      v
                               SQLite star schema
                                      |
                                      v
                            SQL business query exports
                                      |
                                      v
                          KPI and reporting calculations
                                      |
                     +----------------+----------------+
                     |                                 |
                     v                                 v
             Matplotlib reports                Streamlit + Plotly
                                                       |
                                                       v
                                  Filters / SLA / Agents / Explorer
```

## Main modules
- `src/generate_data.py`: creates deterministic synthetic tickets.
- `src/clean_data.py`: normalizes and validates records.
- `src/load_sql.py`: creates and loads the SQLite star schema, then exports SQL results.
- `src/analysis_charts.py`: calculates KPIs and creates static report charts.
- `app/streamlit_app.py`: interactive dark dashboard.
