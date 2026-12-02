#!/usr/bin/env python3
"""Daily Shopify Margin, POAS & Trust Scorecard Slack Digest via DayZero MCP.

Defaults to the zero-auth public sandbox (`https://mcp.ondayzero.com/mcp/demo`).
Run `python bot.py --dry-run` to preview the Slack payload locally.
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.request
from typing import Any


def mcp_call(
    url: str, tool_name: str, arguments: dict[str, Any], token: str | None = None
) -> dict[str, Any]:
    payload = json.dumps(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {"name": tool_name, "arguments": arguments},
        }
    ).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=20) as resp:  # noqa: S310
        body = json.loads(resp.read().decode("utf-8"))
    content = body.get("result", {}).get("content", [])
    if content and isinstance(content[0].get("text"), str):
        return json.loads(content[0]["text"])
    return body.get("result", {})


def format_slack_message(
    entity: str,
    brief: dict[str, Any],
    margins: dict[str, Any],
    scorecard: dict[str, Any],
) -> dict[str, Any]:
    rev = (brief.get("monthly_revenue_cents", 0) or 0) / 100
    cash = (brief.get("cash_balance_cents", 0) or 0) / 100
    gm = brief.get("gross_margin_pct", 0)
    grade = scorecard.get("grade", "A")
    score = scorecard.get("score", 96)
    skus = margins.get("skus", [])
    sku_lines = [
        f"• *{s['sku']}* ({s['name']}): {s['gross_margin_pct']}% GM · *{s['poas']}x POAS*"
        for s in skus[:4]
    ]
    text = (
        f"*DayZero Daily Margin & Close Digest — {entity.title()}*\n"
        f"• Cash: `${cash:,.0f}` | Period Revenue: `${rev:,.0f}` | Landed GM: `{gm}%`\n"
        f"• Trust Scorecard: *Grade {grade} ({score}/100)* | Close: `{brief.get('close_status', 'Day 3')}`\n\n"
        f"*SKU Landed Margin & POAS*\n" + "\n".join(sku_lines)
    )
    return {"text": text}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--entity", default="alpenglow", choices=["alpenglow", "northstar"]
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    mcp_url = os.environ.get("DAYZERO_MCP_URL", "https://mcp.ondayzero.com/mcp/demo")
    token = os.environ.get("DAYZERO_ACCESS_TOKEN")
    brief = mcp_call(mcp_url, "get_daily_brief", {"entity": args.entity}, token)
    margins = mcp_call(mcp_url, "get_inventory_margins", {"entity": args.entity}, token)
    scorecard = mcp_call(mcp_url, "get_trust_scorecard", {"entity": args.entity}, token)
    msg = format_slack_message(args.entity, brief, margins, scorecard)

    if args.dry_run or not os.environ.get("SLACK_WEBHOOK_URL"):
        print(json.dumps(msg, indent=2))
        return

    req = urllib.request.Request(
        os.environ["SLACK_WEBHOOK_URL"],
        data=json.dumps(msg).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:  # noqa: S310
        print(f"Posted Slack digest (HTTP {resp.status})")


if __name__ == "__main__":
    main()
