#!/usr/bin/env python3
r"""Zero-dependency SEC EDGAR 10-K / 8-K / Form 4 & XBRL Financial Facts CLI (Python stdlib only)."""
import argparse
import json
import sys
import time
import urllib.request

HEADERS = {
    "User-Agent": "SecEdgarMcpStarter/1.0 (https://github.com/toanbt09091997/sec-edgar-mcp-starter)",
    "Accept": "application/json",
}


def sec_get(url: str):
    time.sleep(0.15)  # Respect SEC fair-access rate limit (<10 req/s)
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def resolve_cik(ticker: str):
    tk = ticker.strip().upper()
    if tk.isdigit():
        return tk.zfill(10), tk
    tickers = sec_get("https://www.sec.gov/files/company_tickers.json")
    for entry in tickers.values():
        if str(entry.get("ticker", "")).upper() == tk:
            return str(entry["cik_str"]).zfill(10), entry.get("title", tk)
    raise SystemExit(f"Ticker not found in SEC registry: {ticker}")


def latest_gaap(facts: dict, tags: list):
    us_gaap = facts.get("facts", {}).get("us-gaap", {})
    for tag in tags:
        arr = us_gaap.get(tag, {}).get("units", {}).get("USD", [])
        if arr:
            arr_sorted = sorted(arr, key=lambda x: str(x.get("end") or x.get("filed") or ""), reverse=True)
            item = next((x for x in arr_sorted if x.get("form") in ("10-K", "10-Q")), arr_sorted[0])
            return {"value": item.get("val"), "end": item.get("end"), "form": item.get("form"), "filed": item.get("filed")}
    return None


def main():
    p = argparse.ArgumentParser(description="Fetch live SEC EDGAR filings & XBRL financials (zero API key).")
    p.add_argument("ticker", help="US stock ticker (e.g. AAPL, NVDA, MSFT) or 10-digit CIK")
    p.add_argument("--forms", default="10-K,10-Q,8-K,4", help="Comma-separated SEC forms (default: 10-K,10-Q,8-K,4)")
    p.add_argument("--limit", type=int, default=5, help="Max recent filings to return (default: 5)")
    p.add_argument("--financials", action="store_true", help="Include latest XBRL Revenue, Net Income, Assets & Cash")
    args = p.parse_args()

    cik10, title = resolve_cik(args.ticker)
    sub = sec_get(f"https://data.sec.gov/submissions/CIK{cik10}.json")
    forms_set = {f.strip().upper() for f in args.forms.split(",") if f.strip()}
    rec = sub.get("filings", {}).get("recent", {})
    accs = rec.get("accessionNumber", [])
    cik_int = str(int(cik10))

    filings = []
    for i, acc in enumerate(accs):
        form = str(rec.get("form", [])[i]).upper()
        if forms_set and form not in forms_set:
            continue
        doc = rec.get("primaryDocument", [])[i]
        filings.append({
            "form": form,
            "filingDate": rec.get("filingDate", [])[i],
            "reportDate": rec.get("reportDate", [])[i],
            "accessionNumber": acc,
            "url": f"https://www.sec.gov/Archives/edgar/data/{cik_int}/{acc.replace('-', '')}/{doc}",
        })
        if len(filings) >= args.limit:
            break

    out = {"ticker": args.ticker.upper(), "cik": cik10, "company": sub.get("name", title), "filings": filings}
    if args.financials:
        facts = sec_get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik10}.json")
        out["financials"] = {
            "revenue": latest_gaap(facts, ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "SalesRevenueNet"]),
            "netIncome": latest_gaap(facts, ["NetIncomeLoss"]),
            "totalAssets": latest_gaap(facts, ["Assets"]),
            "cash": latest_gaap(facts, ["CashAndCashEquivalentsAtCarryingValue"]),
        }

    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
