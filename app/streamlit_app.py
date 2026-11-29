from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/clean/helpdesk_tickets_clean.csv"

st.set_page_config(
    page_title="IT Service Intelligence | Help-Desk Analytics",
    page_icon="🎫",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dark enterprise-style visual system.
st.markdown("""
<style>
:root { color-scheme: dark; }
.stApp { background: #0b1120; color: #e5e7eb; }
[data-testid="stHeader"] { background: rgba(11,17,32,.92); }
[data-testid="stSidebar"] { background: #111a2e; border-right: 1px solid #26344f; }
.block-container { padding-top: 1.5rem; padding-bottom: 2.5rem; max-width: 1600px; }
.hero {
  background: linear-gradient(120deg,#14233f 0%,#182d4d 55%,#203b59 100%);
  border: 1px solid #2b4669; border-radius: 18px; padding: 22px 26px;
  margin-bottom: 18px;
}
.hero h1 { color: #f8fafc; font-size: 2rem; margin: 0 0 5px 0; }
.hero p { color: #a9bdd7; margin: 0; font-size: .95rem; }
.kpi {
  background: linear-gradient(145deg,#151f33,#111a2b);
  border: 1px solid #293a57; border-radius: 15px; padding: 17px 18px;
  min-height: 112px;
}
.kpi-label { color:#9fb2cc; font-size:.82rem; margin-bottom:7px; }
.kpi-value { color:#f8fafc; font-size:1.85rem; font-weight:750; line-height:1.15; }
.kpi-note { color:#91a4bf; font-size:.76rem; margin-top:6px; }
.section-title { color:#e8eef8; font-size:1.12rem; font-weight:700; margin: 14px 0 8px 0; }
.insight {
  background:#14243a; border:1px solid #294463; border-left:4px solid #38bdf8;
  padding:13px 15px; border-radius:10px; margin-bottom:9px; color:#d8e5f5;
}
.small-muted { color:#8fa3bf; font-size:.8rem; }
div[data-testid="stMetric"] { background:#151f33; border:1px solid #293a57; padding:14px; border-radius:14px; }
div[data-testid="stMetricLabel"] { color:#9fb2cc; }
div[data-testid="stMetricValue"] { color:#f8fafc; }
.stTabs [data-baseweb="tab-list"] { gap:8px; }
.stTabs [data-baseweb="tab"] { background:#121d31; border-radius:8px 8px 0 0; padding:9px 16px; }
</style>
""", unsafe_allow_html=True)

PLOT = {
    "template": "plotly_dark",
    "paper_bgcolor": "rgba(0,0,0,0)",
    "plot_bgcolor": "rgba(0,0,0,0)",
    "font": {"color": "#dce7f5"},
    "margin": {"l": 18, "r": 18, "t": 45, "b": 20},
    "legend": {"orientation": "h", "y": 1.12}
}

@st.cache_data
def load_data():
    data = pd.read_csv(DATA)
    data["created_at"] = pd.to_datetime(data["created_at"], errors="coerce")
    data["resolution_hours"] = pd.to_numeric(data["resolution_hours"], errors="coerce")
    data["satisfaction_score"] = pd.to_numeric(data["satisfaction_score"], errors="coerce")
    data["completed"] = data["status"].isin(["Resolved", "Closed"])
    data["completion_group"] = data["completed"].map({True: "Completed", False: "Open backlog"})
    data["sla_target_hours"] = data["priority"].map({
        "Critical": 4, "High": 8, "Medium": 24, "Low": 48
    })
    # SLA is assessed only for completed tickets with a recorded resolution duration.
    data["sla_result"] = "Not resolved / duration unavailable"
    valid = data["completed"] & data["resolution_hours"].notna()
    data.loc[valid & (data["resolution_hours"] <= data["sla_target_hours"]), "sla_result"] = "Met"
    data.loc[valid & (data["resolution_hours"] > data["sla_target_hours"]), "sla_result"] = "Breached"
    data["month"] = data["created_at"].dt.to_period("M").astype(str)
    return data

def money_num(v):
    return f"{v:,.0f}"

def card(label, value, note=""):
    st.markdown(
        f'<div class="kpi"><div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div><div class="kpi-note">{note}</div></div>',
        unsafe_allow_html=True
    )

if not DATA.exists():
    st.error("Cleaned dataset not found. Run `python run_pipeline.py` from the project root first.")
    st.stop()

df = load_data()

st.markdown("""
<div class="hero">
  <h1>🎫 IT Service Intelligence</h1>
  <p>Help-Desk Ticket Analytics · Operational overview, SLA performance, workload and service quality</p>
</div>
""", unsafe_allow_html=True)

# Sidebar filters preserve and extend the original app's filter controls.
st.sidebar.markdown("## ⚙️ Dashboard Filters")
st.sidebar.caption("All metrics and charts update with your selections.")
regions = st.sidebar.multiselect("Region", sorted(df["region"].dropna().unique()), default=sorted(df["region"].dropna().unique()))
categories = st.sidebar.multiselect("Category", sorted(df["category"].dropna().unique()), default=sorted(df["category"].dropna().unique()))
priorities = st.sidebar.multiselect("Priority", ["Critical","High","Medium","Low"], default=["Critical","High","Medium","Low"])
statuses = st.sidebar.multiselect("Status", sorted(df["status"].dropna().unique()), default=sorted(df["status"].dropna().unique()))
agents = st.sidebar.multiselect("Assigned agent", sorted(df["assigned_agent"].dropna().unique()), default=sorted(df["assigned_agent"].dropna().unique()))
date_min = df["created_at"].min().date()
date_max = df["created_at"].max().date()
date_range = st.sidebar.date_input("Created date range", value=(date_min, date_max), min_value=date_min, max_value=date_max)
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = date_min, date_max

filtered = df[
    df["region"].isin(regions) &
    df["category"].isin(categories) &
    df["priority"].isin(priorities) &
    df["status"].isin(statuses) &
    df["assigned_agent"].isin(agents) &
    df["created_at"].dt.date.between(start_date, end_date)
].copy()

st.sidebar.divider()
st.sidebar.markdown("**Data source**")
st.sidebar.caption("Synthetic academic dataset · 1,200 seeded ticket records")
st.sidebar.caption("Priority-based SLA targets are illustrative assumptions, not HCL policy.")

total = len(filtered)
completed = int(filtered["completed"].sum())
backlog = total - completed
resolution_rate = completed / total * 100 if total else 0
resolved_durations = filtered.loc[filtered["completed"], "resolution_hours"].dropna()
avg_resolution = resolved_durations.mean() if len(resolved_durations) else float("nan")
sla_eligible = filtered["sla_result"].isin(["Met","Breached"])
sla_met = int((filtered["sla_result"] == "Met").sum())
sla_breached = int((filtered["sla_result"] == "Breached").sum())
sla_rate = sla_met / int(sla_eligible.sum()) * 100 if sla_eligible.any() else 0
avg_sat = filtered["satisfaction_score"].mean()

# Main KPI strip.
k1,k2,k3,k4,k5 = st.columns(5)
with k1: card("TOTAL TICKETS", money_num(total), "Records in current filter")
with k2: card("COMPLETED", money_num(completed), f"{resolution_rate:.1f}% completion rate")
with k3: card("OPEN BACKLOG", money_num(backlog), "Open · Pending · In Progress")
with k4: card("AVG. RESOLUTION", f"{avg_resolution:.1f} h" if pd.notna(avg_resolution) else "—", "Completed tickets with duration")
with k5: card("SLA ATTAINMENT", f"{sla_rate:.1f}%", f"{sla_met} met · {sla_breached} breached")

st.markdown('<div class="small-muted">SLA target by priority: Critical 4h · High 8h · Medium 24h · Low 48h. These are illustrative project thresholds only.</div>', unsafe_allow_html=True)

tab_overview, tab_sla, tab_agents, tab_explorer = st.tabs([
    "📊 Executive Overview", "⏱️ SLA & Backlog", "👥 Agent Performance", "🔎 Ticket Explorer"
])

with tab_overview:
    st.markdown('<div class="section-title">Ticket demand and service mix</div>', unsafe_allow_html=True)
    c1,c2 = st.columns(2)
    with c1:
        monthly = filtered.groupby("month").size().reset_index(name="tickets")
        fig = px.line(monthly, x="month", y="tickets", markers=True, title="Monthly ticket trend")
        fig.update_traces(line={"width":3,"color":"#38bdf8"}, marker={"size":7})
        fig.update_layout(**PLOT, xaxis_title="", yaxis_title="Tickets")
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        region_data = filtered.groupby("region").size().reset_index(name="tickets").sort_values("tickets", ascending=True)
        fig = px.bar(region_data, x="tickets", y="region", orientation="h", text="tickets", title="Tickets by region")
        fig.update_traces(marker_color="#60a5fa", textposition="outside")
        fig.update_layout(**PLOT, xaxis_title="Tickets", yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)

    c3,c4 = st.columns(2)
    with c3:
        cat_data = filtered.groupby("category").size().reset_index(name="tickets").sort_values("tickets", ascending=False)
        fig = px.bar(cat_data, x="category", y="tickets", color="category", title="Issue category distribution")
        fig.update_layout(**PLOT, showlegend=False, xaxis_title="", yaxis_title="Tickets")
        st.plotly_chart(fig, use_container_width=True)
    with c4:
        status_data = filtered.groupby("status").size().reset_index(name="tickets")
        fig = px.pie(status_data, names="status", values="tickets", hole=.58, title="Ticket status composition")
        fig.update_layout(**PLOT)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section-title">Auto-generated operational observations</div>', unsafe_allow_html=True)
    insights = []
    if total:
        top_cat = filtered["category"].value_counts()
        top_reg = filtered["region"].value_counts()
        top_pri = filtered["priority"].value_counts()
        if len(top_cat): insights.append(f"Highest ticket volume comes from **{top_cat.index[0]}** ({top_cat.iloc[0]} tickets).")
        if len(top_reg): insights.append(f"**{top_reg.index[0]}** is the busiest region with {top_reg.iloc[0]} tickets.")
        if len(top_pri): insights.append(f"Most common priority is **{top_pri.index[0]}** ({top_pri.iloc[0]} tickets).")
        insights.append(f"The current filter contains **{backlog}** tickets that are not yet marked Resolved or Closed.")
        if sla_eligible.any(): insights.append(f"Among completed tickets with a recorded duration, **{sla_rate:.1f}%** met the illustrative priority-based SLA.")
        if pd.notna(avg_sat): insights.append(f"Average recorded satisfaction is **{avg_sat:.2f}/5**.")
    else:
        insights.append("No tickets match the selected filters. Broaden the filters to see insights.")
    for item in insights:
        st.markdown(f'<div class="insight">✦ {item}</div>', unsafe_allow_html=True)

with tab_sla:
    st.markdown('<div class="section-title">SLA performance and unresolved workload</div>', unsafe_allow_html=True)
    a,b,c = st.columns(3)
    a.metric("SLA met", sla_met)
    b.metric("SLA breached", sla_breached)
    c.metric("Not eligible / unresolved", int((~sla_eligible).sum()))
    x,y = st.columns(2)
    with x:
        sla_data = filtered[filtered["sla_result"].isin(["Met","Breached"])]["sla_result"].value_counts().rename_axis("result").reset_index(name="tickets")
        if not sla_data.empty:
            fig = px.pie(sla_data, names="result", values="tickets", hole=.55, title="SLA outcome (completed tickets only)",
                         color="result", color_discrete_map={"Met":"#22c55e","Breached":"#f97316"})
            fig.update_layout(**PLOT)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No completed tickets with a valid resolution duration in this filter.")
    with y:
        priority_sla = filtered[filtered["sla_result"].isin(["Met","Breached"])].groupby(["priority","sla_result"]).size().reset_index(name="tickets")
        if not priority_sla.empty:
            fig = px.bar(priority_sla, x="priority", y="tickets", color="sla_result", barmode="group",
                         title="SLA outcome by priority", color_discrete_map={"Met":"#22c55e","Breached":"#f97316"})
            fig.update_layout(**PLOT, xaxis_title="", yaxis_title="Tickets")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No SLA-eligible tickets for the current filters.")
    backlog_data = filtered[~filtered["completed"]].groupby(["priority","status"]).size().reset_index(name="tickets")
    if not backlog_data.empty:
        fig = px.bar(backlog_data, x="priority", y="tickets", color="status", barmode="stack", title="Open backlog by priority and status")
        fig.update_layout(**PLOT, xaxis_title="", yaxis_title="Tickets")
        st.plotly_chart(fig, use_container_width=True)
    st.caption("SLA is assessed only for completed tickets with a recorded resolution duration. Open-ticket SLA breach cannot be calculated reliably because the sample does not contain last-updated timestamps.")

with tab_agents:
    st.markdown('<div class="section-title">Support workload and outcomes</div>', unsafe_allow_html=True)
    agent_data = filtered.groupby("assigned_agent").agg(
        assigned_tickets=("ticket_id","count"),
        completed_tickets=("completed","sum"),
        avg_resolution_hours=("resolution_hours","mean"),
        avg_satisfaction=("satisfaction_score","mean")
    ).reset_index()
    agent_data["completion_rate_pct"] = (agent_data["completed_tickets"] / agent_data["assigned_tickets"] * 100).round(1)
    agent_data = agent_data.sort_values("assigned_tickets", ascending=False)
    left,right = st.columns(2)
    with left:
        fig = px.bar(agent_data.sort_values("assigned_tickets"), x="assigned_tickets", y="assigned_agent",
                     orientation="h", title="Assigned ticket workload", text="assigned_tickets")
        fig.update_traces(marker_color="#818cf8", textposition="outside")
        fig.update_layout(**PLOT, xaxis_title="Tickets", yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        fig = px.scatter(agent_data, x="assigned_tickets", y="completion_rate_pct", size="completed_tickets",
                         color="avg_resolution_hours", hover_name="assigned_agent",
                         title="Agent workload vs completion rate",
                         color_continuous_scale="Turbo")
        fig.update_layout(**PLOT, xaxis_title="Assigned tickets", yaxis_title="Completion rate (%)")
        st.plotly_chart(fig, use_container_width=True)
    st.dataframe(agent_data.rename(columns={
        "assigned_agent":"Agent","assigned_tickets":"Assigned tickets",
        "completed_tickets":"Completed tickets","avg_resolution_hours":"Avg resolution (h)",
        "avg_satisfaction":"Avg satisfaction","completion_rate_pct":"Completion rate (%)"
    }).round(2), use_container_width=True, hide_index=True)
    st.caption("Agent comparisons are descriptive and should not be treated as individual employee performance ratings; ticket complexity is not adjusted.")

with tab_explorer:
    st.markdown('<div class="section-title">Search and inspect ticket records</div>', unsafe_allow_html=True)
    search = st.text_input("Search ticket ID or assigned agent", placeholder="e.g. TKT-00025 or Agent 03")
    view = filtered.copy()
    if search.strip():
        mask = view["ticket_id"].str.contains(search.strip(), case=False, na=False) | view["assigned_agent"].str.contains(search.strip(), case=False, na=False)
        view = view[mask]
    display_cols = ["ticket_id","created_at","region","category","priority","status","assigned_agent","resolution_hours","satisfaction_score","sla_result"]
    st.write(f"Showing **{len(view):,}** matching tickets")
    st.dataframe(view[display_cols].sort_values("created_at", ascending=False), use_container_width=True, hide_index=True)
    st.download_button("⬇️ Download filtered tickets (CSV)", view.to_csv(index=False).encode("utf-8"), "helpdesk_filtered_tickets.csv", "text/csv")

st.divider()
st.markdown(
    '<div class="small-muted">IT Service Intelligence · Academic prototype · Synthetic dataset only · '
    'No connection to HCL internal systems or customer records.</div>',
    unsafe_allow_html=True
)
