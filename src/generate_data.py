from pathlib import Path
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

ROOT = Path(__file__).resolve().parents[1]

def build_dataset(n=1200, seed=42):
    rng = np.random.default_rng(seed)
    regions = ["North", "South", "East", "West", "Central"]
    categories = ["Hardware", "Software", "Network", "Access", "Email", "Other"]
    priorities = ["Low", "Medium", "High", "Critical"]
    statuses = ["Resolved", "Closed", "In Progress", "Open", "Pending"]
    agents = [f"Agent {i:02d}" for i in range(1, 21)]
    start = datetime(2025, 1, 1)
    rows = []
    for i in range(1, n + 1):
        created = start + timedelta(days=int(rng.integers(0, 365)),
                                    hours=int(rng.integers(0, 24)),
                                    minutes=int(rng.integers(0, 60)))
        category = rng.choice(categories, p=[.18, .25, .20, .14, .15, .08])
        priority = rng.choice(priorities, p=[.20, .43, .28, .09])
        status = rng.choice(statuses, p=[.48, .18, .14, .12, .08])
        region = rng.choice(regions)
        resolution = None if status in ["Open", "Pending", "In Progress"] else round(float(rng.gamma(2.1, 5.5)), 1)
        if priority == "Critical" and resolution is not None:
            resolution = round(resolution * .55, 1)
        rows.append({
            "ticket_id": f"TKT-{i:05d}",
            "created_at": created.strftime("%Y-%m-%d %H:%M:%S"),
            "resolved_at": (created + timedelta(hours=resolution)).strftime("%Y-%m-%d %H:%M:%S") if resolution is not None else "",
            "region": region, "category": category, "priority": priority, "status": status,
            "assigned_agent": rng.choice(agents),
            "customer_type": rng.choice(["Employee", "Student", "Faculty", "Contractor"]),
            "resolution_hours": resolution,
            "satisfaction_score": int(rng.integers(1, 6)) if status in ["Resolved", "Closed"] else ""
        })
    data = pd.DataFrame(rows)
    # Deliberate data-quality issues for demonstrating the cleaning workflow.
    data = pd.concat([data, data.iloc[[4, 25, 80]]], ignore_index=True)
    data.loc[12, "region"] = ""
    data.loc[18, "category"] = "soft ware"
    data.loc[35, "priority"] = "urgent"
    data.loc[50, "created_at"] = "not-a-date"
    data.loc[60, "resolution_hours"] = -4
    data.loc[75, "satisfaction_score"] = 8
    data.loc[90, "assigned_agent"] = ""
    data.loc[110, "status"] = "in progress"
    return data

def main():
    out = ROOT / "data/raw/helpdesk_tickets.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    build_dataset().to_csv(out, index=False)
    print(f"Saved {out}")
if __name__ == "__main__":
    main()
