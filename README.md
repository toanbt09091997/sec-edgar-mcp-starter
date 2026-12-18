# SEC EDGAR & Form 4 Insider Trades — Zero-Key CLI + MCP Starter

Pull real-time **SEC EDGAR filings (`10-K`, `10-Q`, `8-K`, `Form 4` insider trades)** and **official XBRL GAAP financials (Revenue, Net Income, Total Assets, Cash)** using **Python stdlib only** — zero paid API keys required.

## Quick Start (Python CLI — Zero Dependencies)
```bash
python sec_edgar_cli.py AAPL --forms 10-K,8-K,4 --limit 5 --financials
python sec_edgar_cli.py NVDA --forms 4 --limit 10
```

## Connect Directly to Claude Desktop / Cursor (Managed MCP Server)
Want cloud batch execution across hundreds of tickers with built-in rate-limit compliance and structured datasets? Connect our managed Apify Actor via MCP (`mcp_config.json`):
- **Managed Apify Store Actor:** https://apify.com/toanbd_dev/sec-edgar-filings-insider-monitor

```json
{
  "mcpServers": {
    "sec-edgar-monitor": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "toanbd_dev/sec-edgar-filings-insider-monitor"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Ready-to-Import n8n Automation Bundles
- **[10 Zero-API-Key n8n Workflows Mega-Pack ($29)](https://toanbui4.gumroad.com/l/unyood)** — SEC EDGAR + US FDA Recalls/510(k) + EU TED Tenders + US Federal Register Tariffs + ClinicalTrials + OSV.dev CVEs + Hugging Face LLMs.
- **[B2B AI Agent & n8n Intelligence Kit ($19)](https://toanbui4.gumroad.com/l/cpxos)** — 5 managed MCP + n8n workflows.
- **[B2B Site X-Ray Chrome Extension ($15)](https://toanbui4.gumroad.com/l/fddzk)** — 1-click browser tech stack, email & CSV lead extractor.

## License
MIT
