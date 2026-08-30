PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS companies (
    company_id INTEGER PRIMARY KEY AUTOINCREMENT,
    legal_name TEXT NOT NULL,
    ticker_symbol TEXT,
    jurisdiction TEXT DEFAULT 'US-DE',
    state_registry_id TEXT,
    cik_number TEXT,
    status TEXT CHECK(status IN ('ACTIVE', 'SUSPENDED', 'DISSOLVED', 'BANKRUPT', 'RESTRUCTURED')) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS restructuring_events (
    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
    parent_company_id INTEGER NOT NULL,
    resulting_company_id INTEGER,
    event_type TEXT CHECK(event_type IN ('SPIN_OFF', 'CARVE_OUT', 'CHAPTER_11_REORG', 'CHAPTER_7_LIQUIDATION', 'CHARTER_REVIVAL', 'ASSET_SALE')) NOT NULL,
    announcement_date DATE,
    effective_date DATE NOT NULL,
    sec_filing_type TEXT CHECK(sec_filing_type IN ('FORM_10', 'FORM_8-K', 'FORM_15', 'CHAPTER_11_PLAN', 'OTHER')),
    sec_filing_url TEXT,
    summary_description TEXT,
    FOREIGN KEY (parent_company_id) REFERENCES companies(company_id) ON DELETE CASCADE,
    FOREIGN KEY (resulting_company_id) REFERENCES companies(company_id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS financial_metrics (
    metric_id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER NOT NULL,
    pre_event_valuation_usd REAL,
    post_event_valuation_usd REAL,
    gross_asset_value_usd REAL,
    restructuring_cost_usd REAL,
    liabilities_settled_usd REAL,
    net_payout_usd REAL,
    roi_percentage REAL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (event_id) REFERENCES restructuring_events(event_id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_company_status ON companies(status);
CREATE INDEX IF NOT EXISTS idx_event_type ON restructuring_events(event_type);
