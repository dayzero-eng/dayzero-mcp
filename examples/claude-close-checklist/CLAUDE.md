# DayZero Month-End Close Checklist (Claude Code Agent Instructions)

When asked to run a Month-End Close review via DayZero MCP:

1. **Pull Trust Scorecard & Close Status**
   - Call `get_trust_scorecard` and `get_daily_brief` (or `get_close_checklist` on `/mcp/demo`).
   - Confirm auto-coded share >= 90%, reversal rate <= 1.0%, and zero unlinked clearing residuals.
2. **Verify Balance Sheet & Subledger Tie-Outs**
   - Call `generate_report(report_type="balance_sheet")` and `generate_report(report_type="profit_and_loss")`.
   - Assert `Assets == Liabilities + Equity` to the penny (`$0.00` variance).
   - Confirm Shopify / Stripe Clearing Account (`1080`) equals strictly in-transit payouts.
3. **Check Tax & Nexus Exposure**
   - Call `get_nexus_exposure` across all 51 US states/DC and 14 Canadian GST/HST/PST/QST rules.
   - Flag any jurisdiction at `>= 80%` (Watch) or `>= 100%` (Crossed).
4. **Never Commit Writes Unattended**
   - Always preview journal entries with `dry_run=true`.
   - Present the exact Dr/Cr table and approval URL to the controller before finalizing.
