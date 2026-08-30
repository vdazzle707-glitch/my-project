import sqlite3
import sys

def fetch_restructuring_cases(db_path="restructuring.db"):
    try:
        conn = sqlite3.connect(db_path)
        # Allows accessing columns by name like row['legal_name']
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        query = """
        SELECT 
            p.legal_name AS parent_company,
            p.ticker_symbol AS parent_ticker,
            r.legal_name AS resulting_company,
            r.ticker_symbol AS resulting_ticker,
            e.event_type,
            e.effective_date,
            e.sec_filing_type,
            m.pre_event_valuation_usd,
            m.post_event_valuation_usd,
            m.net_payout_usd,
            m.roi_percentage
        FROM restructuring_events e
        JOIN companies p ON e.parent_company_id = p.company_id
        LEFT JOIN companies r ON e.resulting_company_id = r.company_id
        LEFT JOIN financial_metrics m ON e.event_id = m.event_id
        ORDER BY m.roi_percentage DESC;
        """

        cursor.execute(query)
        rows = cursor.fetchall()

        if not rows:
            print("No restructuring cases found in the database.")
            return

        print("\n" + "=" * 80)
        print(f"{'CORPORATE RESTRUCTURING & SPIN-OFF REPORT':^80}")
        print("=" * 80 + "\n")

        for idx, row in enumerate(rows, 1):
            parent = f"{row['parent_company']} ({row['parent_ticker'] or 'N/A'})"
            resulting = f"{row['resulting_company']} ({row['resulting_ticker'] or 'N/A'})" if row['resulting_company'] else "None (Liquidated)"
            
            pre_val = f"${row['pre_event_valuation_usd']:,.2f}" if row['pre_event_valuation_usd'] else "N/A"
            post_val = f"${row['post_event_valuation_usd']:,.2f}" if row['post_event_valuation_usd'] else "N/A"
            net_payout = f"${row['net_payout_usd']:,.2f}" if row['net_payout_usd'] else "N/A"
            roi = f"{row['roi_percentage']:.2f}%" if row['roi_percentage'] is not None else "N/A"

            print(f"Case #{idx}: {row['parent_company']} ➔ {row['resulting_company'] or 'Dissolution'}")
            print(f"  • Event Type:      {row['event_type']} (Effective: {row['effective_date']})")
            print(f"  • SEC Filing:      {row['sec_filing_type'] or 'N/A'}")
            print(f"  • Pre-Valuation:   {pre_val}")
            print(f"  • Post-Valuation:  {post_val}")
            print(f"  • Net Payout:      {net_payout}")
            print(f"  • ROI Generated:   {roi}")
            print("-" * 80)

        conn.close()

    except sqlite3.Error as e:
        print(f"Database error: {e}", file=sys.stderr)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)

if __name__ == "__main__":
    fetch_restructuring_cases()
