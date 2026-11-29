from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/"data/clean/helpdesk_tickets_clean.csv"
CHARTS = ROOT/"reports/charts"

def calculate_kpis(df):
    total = int(len(df))
    resolved = int(df["status"].isin(["Resolved","Closed"]).sum())
    open_like = int(df["status"].isin(["Open","Pending","In Progress"]).sum())
    valid_resolution = df["resolution_hours"].dropna()
    resolved_under_24 = int((valid_resolution <= 24).sum())
    return {
        "total_tickets": total,
        "resolved_or_closed_tickets": resolved,
        "open_pending_in_progress_tickets": open_like,
        "resolution_rate_percent": round(resolved/total*100,2) if total else 0,
        "average_resolution_hours": round(float(valid_resolution.mean()),2) if len(valid_resolution) else None,
        "median_resolution_hours": round(float(valid_resolution.median()),2) if len(valid_resolution) else None,
        "within_24h_percent_of_resolved_with_duration": round(resolved_under_24/len(valid_resolution)*100,2) if len(valid_resolution) else 0,
        "average_satisfaction": round(float(df["satisfaction_score"].dropna().mean()),2) if df["satisfaction_score"].notna().any() else None,
        "assumption": "Illustrative 24-hour target; not an HCL service-level commitment."
    }

def make_chart(series, title, xlabel, ylabel, filename, kind="bar"):
    plt.figure(figsize=(9,5))
    if kind == "line":
        plt.plot(series.index.astype(str), series.values, marker="o")
    else:
        plt.bar(series.index.astype(str), series.values)
    plt.title(title); plt.xlabel(xlabel); plt.ylabel(ylabel)
    plt.xticks(rotation=35, ha="right"); plt.tight_layout()
    plt.savefig(CHARTS/filename,dpi=150); plt.close()

def main():
    df = pd.read_csv(DATA)
    df["created_at"] = pd.to_datetime(df["created_at"])
    CHARTS.mkdir(parents=True,exist_ok=True)
    kpis = calculate_kpis(df)
    # Illustrative priority-based SLA targets; not HCL policy.
    targets = {"Critical": 4, "High": 8, "Medium": 24, "Low": 48}
    df["sla_target_hours"] = df["priority"].map(targets)
    eligible = df["status"].isin(["Resolved", "Closed"]) & df["resolution_hours"].notna()
    met = eligible & (df["resolution_hours"] <= df["sla_target_hours"])
    breached = eligible & (df["resolution_hours"] > df["sla_target_hours"])
    kpis["priority_sla_targets_hours"] = targets
    kpis["priority_sla_met_tickets"] = int(met.sum())
    kpis["priority_sla_breached_tickets"] = int(breached.sum())
    kpis["priority_sla_attainment_percent"] = round(float(met.sum()/eligible.sum()*100), 2) if eligible.sum() else 0
    kpis["sla_assumption"] = "Critical 4h, High 8h, Medium 24h, Low 48h; illustrative academic thresholds, not HCL policy."
    agent = df.groupby("assigned_agent").agg(assigned_tickets=("ticket_id","count"), completed_tickets=("status",lambda x: x.isin(["Resolved","Closed"]).sum())).reset_index()
    agent["completion_rate_percent"] = (agent["completed_tickets"]/agent["assigned_tickets"]*100).round(2)
    agent.to_csv(ROOT/"reports/agent_performance.csv", index=False)
    (ROOT/"reports/kpis.json").write_text(json.dumps(kpis,indent=2),encoding="utf-8")
    monthly = df.groupby(df["created_at"].dt.to_period("M")).size()
    region = df.groupby("region").size().sort_values(ascending=False)
    category = df.groupby("category").size().sort_values(ascending=False)
    status = df.groupby("status").size().sort_values(ascending=False)
    make_chart(monthly,"Monthly Ticket Trend","Month","Tickets","monthly_trend.png","line")
    make_chart(region,"Tickets by Region","Region","Tickets","by_region.png")
    make_chart(category,"Tickets by Category","Category","Tickets","by_category.png")
    make_chart(status,"Tickets by Status","Status","Tickets","by_status.png")
    print(json.dumps(kpis,indent=2))
if __name__ == "__main__":
    main()
