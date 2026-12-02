# Shopify Daily Margin & Clearing Digest Slack Bot

Posts a daily 9:00 AM Slack summary combining:
- Net Shopify USD & CAD revenue
- 6-layer landed COGS & gross margin %
- Per-SKU POAS (Profit on Ad Spend)
- Day-3 Close & Trust Scorecard status
- US/Canada sales tax nexus alerts

## Quickstart (Zero Credentials via `/mcp/demo`)

```bash
python bot.py --dry-run
```

To post to Slack:

```bash
export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/..."
export DAYZERO_MCP_URL="https://mcp.ondayzero.com/mcp/demo"
python bot.py
```

For production ledgers, point `DAYZERO_MCP_URL` at `https://mcp.ondayzero.com/mcp` with a read-only OAuth Bearer token (`DAYZERO_ACCESS_TOKEN`).
