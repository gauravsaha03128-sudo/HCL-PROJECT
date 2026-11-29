# Prompt-Pack Mapping (from the supplied screenshots)

The project follows the readable prompts and route notes visible in the two screenshots.

| Prompt | Visible instruction | Project implementation |
|---|---|---|
| P1 | Define the IT Help-Desk Ticket Analysis problem, objectives, and five business questions | `docs/01_Synopsis.md`, `docs/03_Business_Questions.md` |
| P2 | One-page synopsis with problem, objectives, scope, data source, tools, deliverables, six-week plan, outcome | `docs/01_Synopsis.md` |
| P3 | SRS with introduction, overall description, functional/non-functional requirements, data requirements, acceptance criteria | `docs/02_SRS.md` |
| P4 | Suggest public datasets or generate synthetic data with quality problems and a fixed-seed script | Synthetic data in `data/raw/`; generator `src/generate_data.py` |
| P5 | Data dictionary for CSV headers | `docs/Data_Dictionary.xlsx` |
| P6 | Pandas cleaning script, issue counts, cleaned CSV, quality log; do not silently drop rows | `src/clean_data.py`, `data/clean/`, `reports/data_quality_log.csv` |
| P7 | SQLite star schema with keys and constraints; explain ER diagram | `sql/schema.sql`; relationship description below |
| P8 | SQLite load and seven business SQL queries with exported results | `src/load_sql.py`, `sql/queries.sql`, `outputs/sql/` |
| P9 | KPIs and four charts: monthly trend, region, category/problem area, plus assumptions | `src/analysis_charts.py`, `reports/kpis.json`, `reports/charts/` |
| P10 | Jupyter notebook with markdown before each code cell and insights/recommendations | `notebooks/Analysis.ipynb` |
| P11 | Streamlit app with sidebar filters, four KPI tiles, three charts, source caption | `app/streamlit_app.py` |
| P12-P13 | Power BI route | Not selected; P11 Streamlit route is selected |
| P14 | Excel route | Not selected; P11 Streamlit route is selected |

## Star-schema / ER diagram description (P7)
`fact_tickets` is the central fact table. Each ticket has foreign keys to:
- `dim_date` through `created_date_id`
- `dim_region` through `region_id`
- `dim_category` through `category_id`
- `dim_priority` through `priority_id`
- `dim_status` through `status_id`
- `dim_agent` through `agent_id`

Each dimension has a one-to-many relationship to `fact_tickets`. `ticket_id` is the primary key of the fact table. The fact table also stores customer type, resolution hours, and satisfaction score.

**Screenshot limitation:** The screenshots show the header note that P15-P18 apply to every route, but the actual P15-P18 rows are not visible. Their exact prompt wording cannot be followed without the missing rows. No unseen prompts have been invented for this build.
