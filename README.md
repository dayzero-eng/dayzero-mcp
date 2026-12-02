# DayZero Accounting MCP

Connect Claude, ChatGPT, Cursor, Codex and other MCP clients to [DayZero](https://www.ondayzero.com), AI-native double-entry accounting: books, bank reconciliation, invoices, bills, inventory, month-end close and financial reports.

DayZero's MCP server is hosted. There is nothing to install or run: add the URL to your client and sign in. This repository holds the server's [MCP Registry](https://registry.modelcontextprotocol.io) entry and starter templates.

| | |
|---|---|
| Server URL | `https://mcp.ondayzero.com/mcp` |
| Transport | Streamable HTTP |
| Sign-in | OAuth 2.1 with PKCE, in your browser |
| Try without an account | `https://mcp.ondayzero.com/mcp/demo` (read-only sample books) |
| Registry name | `io.github.dayzero-eng/dayzero-accounting` |
| Docs | <https://www.ondayzero.com/docs/guides/mcp> |

## Connect

**Claude** (web, desktop, mobile): [Add DayZero to Claude](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=DayZero&connectorUrl=https%3A%2F%2Fmcp.ondayzero.com%2Fmcp)

**Claude Code**

```bash
claude mcp add --transport http dayzero https://mcp.ondayzero.com/mcp
```

**Cursor, VS Code and other clients** that read an `mcp.json`:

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

Your client opens a browser window where you sign in to DayZero and approve access. No API keys or tokens to copy.

## Try it without an account

`https://mcp.ondayzero.com/mcp/demo` needs no sign-in. It serves read-only tools over two sample ledgers: Alpenglow Goods (US and Canada Shopify consumer goods) and Northstar Cloud (seed-stage SaaS).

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

## Safety

- Tools that change your books take `dry_run=true`, so an agent can show you the result before anything is saved.
- High-impact writes return an approval link. A person approves or declines in DayZero before the change is made.
- Access is scoped: `mcp:read` for reading and `mcp:write` for changes.

## Templates

Starter projects in [`examples/`](examples):

- [`dayzero-cfo-agent`](examples/dayzero-cfo-agent): MCP config and prompts for P&L, cash, margin and investor updates.
- [`shopify-daily-margin-slack-bot`](examples/shopify-daily-margin-slack-bot): a Python script that posts a daily margin digest to Slack.
- [`claude-close-checklist`](examples/claude-close-checklist): a `CLAUDE.md` for a month-end close review.

## Registry entry

[`server.json`](server.json) is the entry published to the official MCP Registry. A change to it on `main` is published by the [Publish to MCP Registry](.github/workflows/publish-registry.yml) workflow.

## Support

- Docs: <https://www.ondayzero.com/docs/guides/mcp>
- Email: <support@ondayzero.com>

The templates and registry entry here are MIT licensed. The DayZero service itself is covered by its [terms](https://www.ondayzero.com/terms) and [privacy policy](https://www.ondayzero.com/privacy).
