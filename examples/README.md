# DayZero Open-Source MCP Agent Templates

Production-ready MIT templates for connecting **Claude Desktop, Claude Code, Cursor, OpenCode, and custom Python/TypeScript agents** to DayZero's double-entry general ledger over Streamable HTTP MCP.

## Zero-Auth Sandbox (`/mcp/demo`)

Test any template immediately with **zero signup and zero credentials** against penny-balanced sandbox ledgers (`alpenglow` — US/Canada Shopify CPG, and `northstar` — Seed B2B SaaS):

```json
{
  "mcpServers": {
    "dayzero-demo": {
      "type": "http",
      "url": "https://mcp.ondayzero.com/mcp/demo"
    }
  }
}
```

## Production Ledger (`/mcp` — OAuth 2.1 + PKCE)

```json
{
  "mcpServers": {
    "dayzero": {
      "type": "http",
      "url": "https://mcp.ondayzero.com/mcp"
    }
  }
}
```

Claim **3 months free** on DayZero Self-Directed with promo code **`AGENT3M`** at `https://www.ondayzero.com/signup?promo=AGENT3M`.

## Templates Included

1. **`dayzero-cfo-agent/`** — Executive CFO & runway prompt library + Claude/Cursor MCP config for P&L, cash burn, SKU landed margin, and investor updates.
2. **`shopify-daily-margin-slack-bot/`** — Lightweight Python script that queries DayZero MCP (or `/mcp/demo`) and posts a daily Shopify Contribution Margin, POAS & Clearing Variance digest to Slack.
3. **`claude-close-checklist/`** — Drop-in `CLAUDE.md` autonomous Day-3 Close reviewer that inspects Trust Scorecard blockers, uncategorized spend, and proposes dry-run JEs behind human approval gates.
