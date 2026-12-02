# DayZero CFO Agent (`dayzero-cfo-agent`)

Turn Claude Desktop, Claude Code, or Cursor into a real-time CFO grounded in a penny-balanced double-entry general ledger.

## 1. Add DayZero MCP

Copy `mcp.json` into your project root (`.mcp.json` for Claude Code / `.cursor/mcp.json` for Cursor).

- **Try instantly with no account:** uses `https://mcp.ondayzero.com/mcp/demo` (Alpenglow Goods US/CA Shopify CPG + Northstar Cloud Seed SaaS).
- **Switch to your live books:** point `"url"` to `https://mcp.ondayzero.com/mcp` and sign in via OAuth 2.1 + PKCE.

## 2. Example Prompts

1. *"Pull Alpenglow's October P&L and Balance Sheet from `dayzero-demo`. Verify Assets = Liabilities + Equity and list our top 3 SKUs by POAS."*
2. *"Check our US state and Canadian provincial sales tax nexus exposure. Which jurisdictions are crossed vs. approaching 80%?"*
3. *"Draft a 5-bullet Series A investor update for Northstar Cloud citing our Trust Scorecard grade, Default-Alive runway, and ASC 606 deferred revenue."*
4. *"Compare our landed COGS with ocean freight and US CBP / Canada CBSA duties capitalized vs. expensed."*

## 3. Claim 3 Months Free

Ready to connect your real QuickBooks, Xero, Shopify, Stripe, or Mercury/Float accounts? Start with promo code **`AGENT3M`**:
`https://www.ondayzero.com/signup?promo=AGENT3M`
