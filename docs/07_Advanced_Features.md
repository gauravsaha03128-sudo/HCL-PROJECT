# Advanced Dashboard Features

## New capabilities
- Dark enterprise-style Streamlit interface with responsive layout.
- Interactive Plotly charts.
- Original Region, Category, Priority, and Status filters retained.
- Additional Assigned Agent and Created Date filters.
- Executive overview with dynamic KPIs and generated operational observations.
- Priority-based SLA view with transparent project assumptions.
- Agent workload and completion-rate comparisons.
- Ticket explorer with ticket/agent search and CSV export.

## Illustrative SLA thresholds
| Priority | Target |
|---|---:|
| Critical | 4 hours |
| High | 8 hours |
| Medium | 24 hours |
| Low | 48 hours |

These thresholds are project assumptions only and must not be represented as HCL policy. SLA calculations are restricted to completed tickets with a valid resolution duration. The dataset does not contain last-updated timestamps, so an SLA breach for unresolved tickets cannot be determined reliably.

## Limitations
- Synthetic dataset; not actual HCL data.
- Agent metrics are descriptive, not employee ratings. Ticket complexity is not normalized.
- No live ticketing-system integration.
- No predictive machine-learning model is included in this Advanced version.
