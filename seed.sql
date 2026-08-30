INSERT INTO companies (legal_name, ticker_symbol, jurisdiction, cik_number, status)
VALUES ('eBay Inc.', 'EBAY', 'US-DE', '0001065088', 'ACTIVE');

INSERT INTO companies (legal_name, ticker_symbol, jurisdiction, cik_number, status)
VALUES ('PayPal Holdings, Inc.', 'PYPL', 'US-DE', '0001633917', 'ACTIVE');

INSERT INTO restructuring_events (parent_company_id, resulting_company_id, event_type, announcement_date, effective_date, sec_filing_type)
VALUES (1, 2, 'SPIN_OFF', '2014-09-30', '2015-07-17', 'FORM_10');

INSERT INTO financial_metrics (event_id, pre_event_valuation_usd, post_event_valuation_usd, gross_asset_value_usd, restructuring_cost_usd, net_payout_usd, roi_percentage)
VALUES (1, 32000000000.00, 49000000000.00, 12500000000.00, 150000000.00, 12350000000.00, 38.5);
