from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from bs4 import BeautifulSoup
import sys

# SEC EDGAR RSS Feed URL for filings containing "Form 10"
SEC_RSS_URL = "https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent&type=10&company=&datea=&dateb=&owner=include&count=40&output=atom"

# SEC User-Agent declaration (MUST follow SEC policy: Name email@domain.com)
USER_AGENT = "RestructuringTracker contact@example.com"

def fetch_sec_form10_filings():
    print("Fetching latest Form 10 filings from SEC EDGAR...\n")
    
    req = Request(
        SEC_RSS_URL,
        headers={"User-Agent": USER_AGENT}
    )

    try:
        with urlopen(req) as response:
            xml_data = response.read()

        # Using built-in html.parser instead of external lxml/xml parser
        soup = BeautifulSoup(xml_data, "html.parser")
        entries = soup.find_all("entry")

        if not entries:
            print("No recent Form 10 filings found in the feed.")
            return

        print("=" * 80)
        print(f"{'SEC EDGAR FORM 10 (SPIN-OFF) FILINGS':^80}")
        print("=" * 80 + "\n")

        filing_count = 0
        for entry in entries:
            title_tag = entry.find("title")
            title = title_tag.text if title_tag else "N/A"
            
            link_tag = entry.find("link")
            filing_url = link_tag.get("href") if link_tag else "N/A"
            
            updated_tag = entry.find("updated")
            updated = updated_tag.text if updated_tag else "N/A"

            if "10" in title:
                filing_count += 1
                print(f"[{filing_count}] Title: {title}")
                print(f"    • Updated: {updated}")
                print(f"    • Link:    {filing_url}")
                print("-" * 80)

        print(f"\nCompleted. Found {filing_count} relevant filing(s).")

    except HTTPError as e:
        print(f"HTTP Error {e.code}: {e.reason}", file=sys.stderr)
    except URLError as e:
        print(f"URL Error: {e.reason}", file=sys.stderr)
    except Exception as e:
        print(f"Unexpected Error: {e}", file=sys.stderr)

if __name__ == "__main__":
    fetch_sec_form10_filings()
