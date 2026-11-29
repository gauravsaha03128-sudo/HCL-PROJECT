PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS dim_region (
    region_id INTEGER PRIMARY KEY,
    region_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_category (
    category_id INTEGER PRIMARY KEY,
    category_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_priority (
    priority_id INTEGER PRIMARY KEY,
    priority_name TEXT NOT NULL UNIQUE,
    CHECK (priority_name IN ('Low','Medium','High','Critical'))
);

CREATE TABLE IF NOT EXISTS dim_status (
    status_id INTEGER PRIMARY KEY,
    status_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_agent (
    agent_id INTEGER PRIMARY KEY,
    agent_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_date (
    date_id INTEGER PRIMARY KEY,
    full_date TEXT NOT NULL UNIQUE,
    year INTEGER NOT NULL,
    month INTEGER NOT NULL,
    month_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS fact_tickets (
    ticket_id TEXT PRIMARY KEY,
    created_date_id INTEGER NOT NULL,
    region_id INTEGER NOT NULL,
    category_id INTEGER NOT NULL,
    priority_id INTEGER NOT NULL,
    status_id INTEGER NOT NULL,
    agent_id INTEGER NOT NULL,
    customer_type TEXT NOT NULL,
    resolution_hours REAL,
    satisfaction_score INTEGER,
    CHECK (resolution_hours IS NULL OR resolution_hours >= 0),
    CHECK (satisfaction_score IS NULL OR satisfaction_score BETWEEN 1 AND 5),
    FOREIGN KEY (created_date_id) REFERENCES dim_date(date_id),
    FOREIGN KEY (region_id) REFERENCES dim_region(region_id),
    FOREIGN KEY (category_id) REFERENCES dim_category(category_id),
    FOREIGN KEY (priority_id) REFERENCES dim_priority(priority_id),
    FOREIGN KEY (status_id) REFERENCES dim_status(status_id),
    FOREIGN KEY (agent_id) REFERENCES dim_agent(agent_id)
);
