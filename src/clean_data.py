from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/helpdesk_tickets.csv"
CLEAN_DIR = ROOT / "data/clean"
LOG = ROOT / "reports/data_quality_log.csv"

def clean_dataset(df):
    df = df.copy()
    log = []
    def record(issue, rule, count):
        log.append({"issue": issue, "rule_applied": rule, "rows_affected": int(count)})

    before = len(df)
    df = df.drop_duplicates(subset=["ticket_id"], keep="first")
    record("Duplicate ticket IDs", "Keep the first row for each ticket_id", before-len(df))

    df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")
    invalid_dates = int(df["created_at"].isna().sum())
    # Retain rows; impute invalid creation dates with the median valid date.
    median_date = df["created_at"].dropna().median()
    df["created_at"] = df["created_at"].fillna(median_date)
    record("Missing/invalid created_at", "Parse dates; replace invalid values with median valid created_at", invalid_dates)

    for col in ["region", "category", "priority", "status", "assigned_agent"]:
        df[col] = df[col].astype("string").str.strip()
    df["region"] = df["region"].replace("", pd.NA).fillna("Unknown")
    record("Missing region", "Replace blank region with Unknown", int((df["region"] == "Unknown").sum()))

    bad_category = int((df["category"].str.lower().isin(["soft ware"]) | (df["category"] != df["category"].str.title())).sum())
    df["category"] = df["category"].str.lower().replace({"soft ware": "software"})
    df["category"] = df["category"].str.title()
    record("Inconsistent category labels", "Normalize case and map 'soft ware' to 'Software'", bad_category)

    bad_priority = int((df["priority"].str.lower().isin(["urgent"]) | (df["priority"] != df["priority"].str.title())).sum())
    df["priority"] = df["priority"].str.lower().replace({"urgent": "critical"})
    df["priority"] = df["priority"].str.title()
    record("Inconsistent priority labels", "Map urgent to Critical and standardize capitalization", bad_priority)

    bad_status = int((df["status"].str.lower() == "in progress").sum() + (df["status"] != df["status"].str.title()).sum())
    df["status"] = df["status"].str.lower().replace({"in progress": "In Progress"})
    df["status"] = df["status"].str.title()
    record("Inconsistent status labels", "Standardize status capitalization", bad_status)

    df["assigned_agent"] = df["assigned_agent"].replace("", pd.NA).fillna("Unassigned")
    record("Missing assigned agent", "Replace blank agent with Unassigned", int((df["assigned_agent"] == "Unassigned").sum()))

    df["resolution_hours"] = pd.to_numeric(df["resolution_hours"], errors="coerce")
    invalid_resolution = int((df["resolution_hours"] < 0).sum())
    df.loc[df["resolution_hours"] < 0, "resolution_hours"] = pd.NA
    record("Negative resolution duration", "Convert negative durations to missing; do not invent a duration", invalid_resolution)

    df["satisfaction_score"] = pd.to_numeric(df["satisfaction_score"], errors="coerce")
    invalid_sat = int((~df["satisfaction_score"].between(1,5) & df["satisfaction_score"].notna()).sum())
    df.loc[~df["satisfaction_score"].between(1,5), "satisfaction_score"] = pd.NA
    record("Satisfaction outside 1-5", "Set out-of-range scores to missing", invalid_sat)

    # Normalize date output for CSV and derive month field.
    df["created_at"] = df["created_at"].dt.strftime("%Y-%m-%d %H:%M:%S")
    df["resolved_at"] = df["resolved_at"].replace("", pd.NA)
    df["resolved_at"] = pd.to_datetime(df["resolved_at"], errors="coerce").dt.strftime("%Y-%m-%d %H:%M:%S")
    df["resolution_hours"] = df["resolution_hours"].round(1)
    df["satisfaction_score"] = df["satisfaction_score"].astype("Int64")
    df["month"] = pd.to_datetime(df["created_at"]).dt.to_period("M").astype(str)
    return df, pd.DataFrame(log)

def main():
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    (ROOT/"reports").mkdir(exist_ok=True)
    data = pd.read_csv(RAW)
    cleaned, quality = clean_dataset(data)
    cleaned.to_csv(CLEAN_DIR/"helpdesk_tickets_clean.csv", index=False)
    quality.to_csv(LOG, index=False)
    print(f"Cleaned {len(cleaned)} tickets; no ticket rows silently dropped.")
    print(quality.to_string(index=False))
if __name__ == "__main__":
    main()
