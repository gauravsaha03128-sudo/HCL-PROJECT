# Software Requirements Specification (SRS)

## 1. Introduction
### Purpose
Specify the requirements for an academic IT Help-Desk Ticket Analysis application.

### Intended users
Student developer, project evaluator, and users exploring service-ticket patterns.

### Assumptions and constraints
- Dataset is synthetic and contains no real HCL/customer records.
- Python 3.10+ is installed.
- Dashboard is run locally using Streamlit.
- A 24-hour resolution reference is illustrative only.

## 2. Overall description
The system imports ticket CSV data, validates and cleans it, stores it in a SQLite star schema, calculates KPIs, generates charts, and displays filtered results through a web dashboard.

## 3. Functional requirements
| ID | Requirement | Priority |
|---|---|---|
| FR1 | The system shall read ticket records from a CSV file. | High |
| FR2 | The system shall identify and log duplicate ticket IDs. | High |
| FR3 | The system shall normalize category, priority, and status labels. | High |
| FR4 | The system shall handle missing and invalid values without silently dropping rows. | High |
| FR5 | The system shall save a cleaned CSV and data-quality log. | High |
| FR6 | The system shall create a SQLite star-schema database. | High |
| FR7 | The system shall execute seven SQL business queries and export results. | Medium |
| FR8 | The system shall calculate ticket and resolution KPIs. | High |
| FR9 | The system shall generate four labeled charts. | Medium |
| FR10 | The dashboard shall filter by region, category, priority, and status. | High |
| FR11 | The dashboard shall show four KPI tiles and at least three charts. | High |
| FR12 | The dashboard shall allow filtered data to be downloaded as CSV. | Medium |

## 4. Non-functional requirements
| ID | Requirement | Measurement |
|---|---|---|
| NFR1 | Reproducibility | Same fixed seed produces the same raw dataset. |
| NFR2 | Data integrity | Unique ticket IDs and valid foreign keys in database. |
| NFR3 | Traceability | Each cleaning rule is recorded with affected row count. |
| NFR4 | Usability | Dashboard filters and labels are understandable. |
| NFR5 | Maintainability | Source code is split into separate pipeline modules. |
| NFR6 | Portability | Runs on Python 3.10+ with listed dependencies. |

## 5. Data requirements
Ticket fields include ticket_id, created_at, resolved_at, region, category, priority, status, assigned_agent, customer_type, resolution_hours, and satisfaction_score.

## 6. Acceptance criteria
- Pipeline completes without errors after dependencies are installed.
- Cleaned output and quality log are created.
- SQLite database contains dimension tables and fact_tickets.
- Seven query CSV files are exported.
- KPI JSON and four PNG charts are created.
- Streamlit dashboard loads and filters data.
- Project limitations and synthetic-data assumptions are documented.
