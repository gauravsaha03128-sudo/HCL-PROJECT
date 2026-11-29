from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT/"data/clean/helpdesk_tickets_clean.csv"
DB = ROOT/"data/processed/helpdesk.db"

def main():
    data = pd.read_csv(CLEAN)
    data["created_at"] = pd.to_datetime(data["created_at"])
    DB.parent.mkdir(parents=True, exist_ok=True)
    if DB.exists(): DB.unlink()
    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript((ROOT/"sql/schema.sql").read_text(encoding="utf-8"))

    def load_dim(table, col, id_col, values):
        dim = pd.DataFrame({col: sorted(values)})
        dim.insert(0, id_col, range(1, len(dim)+1))
        dim.to_sql(table, con, if_exists="append", index=False)
        return dict(zip(dim[col], dim[id_col]))

    region_map = load_dim("dim_region","region_name","region_id",data["region"].unique())
    category_map = load_dim("dim_category","category_name","category_id",data["category"].unique())
    priority_map = load_dim("dim_priority","priority_name","priority_id",data["priority"].unique())
    status_map = load_dim("dim_status","status_name","status_id",data["status"].unique())
    agent_map = load_dim("dim_agent","agent_name","agent_id",data["assigned_agent"].unique())

    dates = pd.DataFrame({"full_date": sorted(data["created_at"].dt.strftime("%Y-%m-%d").unique())})
    dates["date_id"] = range(1,len(dates)+1)
    dates["year"] = pd.to_datetime(dates["full_date"]).dt.year
    dates["month"] = pd.to_datetime(dates["full_date"]).dt.month
    dates["month_name"] = pd.to_datetime(dates["full_date"]).dt.month_name()
    dates[["date_id","full_date","year","month","month_name"]].to_sql("dim_date",con,index=False,if_exists="append")
    date_map = dict(zip(dates["full_date"],dates["date_id"]))

    fact = pd.DataFrame({
        "ticket_id": data["ticket_id"],
        "created_date_id": data["created_at"].dt.strftime("%Y-%m-%d").map(date_map),
        "region_id": data["region"].map(region_map),
        "category_id": data["category"].map(category_map),
        "priority_id": data["priority"].map(priority_map),
        "status_id": data["status"].map(status_map),
        "agent_id": data["assigned_agent"].map(agent_map),
        "customer_type": data["customer_type"],
        "resolution_hours": data["resolution_hours"],
        "satisfaction_score": data["satisfaction_score"]
    })
    fact.to_sql("fact_tickets",con,index=False,if_exists="append")
    query_text = (ROOT/"sql/queries.sql").read_text(encoding="utf-8")
    (ROOT/"outputs/sql").mkdir(parents=True,exist_ok=True)
    for i, statement in enumerate([s.strip() for s in query_text.split(";") if s.strip()],1):
        if statement.startswith("--"):
            statement = "\n".join(line for line in statement.splitlines() if not line.strip().startswith("--"))
        if statement.strip():
            result = pd.read_sql_query(statement,con)
            result.to_csv(ROOT/f"outputs/sql/query_{i}.csv",index=False)
    con.close()
    print(f"Built SQLite star schema at {DB}")
if __name__ == "__main__":
    main()
