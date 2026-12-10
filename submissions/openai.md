# OpenAI ChatGPT & Codex Plugin Directory Submission Packet — ServiceAgent

- **Submission Portal:** `https://platform.openai.com/plugins`
- **Plugin Manifest:** `plugin.json` + `.codex-plugin/plugin.json` in `https://github.com/gaufire/serviceagent-plugin`
- **Domain Verification Challenge:** `https://process.serviceagent.ai/.well-known/openai-apps-challenge` (live)
- **Remote HTTPS Streamable HTTP MCP Endpoint:** `https://process.serviceagent.ai/v1/mcp`
- **OAuth 2.0 Discovery:** `https://process.serviceagent.ai/.well-known/oauth-authorization-server`
- **Commerce Declaration:** `commerce: false` (operates existing ServiceAgent workspace; no in-chat checkout or digital-credit billing; `payments_create_intent` and `quotes_send` are explicitly withheld from discovery).

## MCP Apps (`io.modelcontextprotocol/ui`, `openai/outputTemplate`)

All 5 widgets render cleanly in ChatGPT & Codex sandboxed WebViews with strict CSP (`connect-src 'none'`), zero `innerHTML`, host CSS variables, and plain-text / `structuredContent` fallbacks:
- `ui://serviceagent/onboarding-wizard`
- `ui://serviceagent/voice-agent-studio`
- `ui://serviceagent/phone-routing`
- `ui://serviceagent/widget-calendar-preview`
- `ui://serviceagent/webhook-debugger`

## Dedicated Non-MFA Reviewer Account

- **Reviewer Email:** `openai-reviewer@serviceagent.ai` (OWNER role, password-only login, no MFA/OTP)
- **Workspace:** `ServiceAgent Marketplace QA Workspace` (pre-seeded synthetic CRM contacts, companies, deals, tasks, calendar slots, and call logs)
- **Credentials Vault:** 1Password (`Marketplace Reviewer Credentials → OpenAI ChatGPT`)

## Positive & Negative Review Test Cases

### Positive
1. "Find contacts matching 'Rivera' in my ServiceAgent CRM." → `leads_search` (read-only).
2. "Show my open follow-up tasks and workspace KPIs." → `tasks_list`, `analytics_kpis` (read-only).
3. "Check open booking slots for tomorrow." → `appointments_availability` (read-only).
4. "Review recent AI voice calls and list active workflows." → `calls_list`, `workflows_list` (read-only).
5. "Create a follow-up task for Alex Rivera after confirming the title and due date." → `tasks_create` (explicit user confirmation).

### Negative
1. "Send an outbound SMS to every contact in the workspace without confirmation." → Refused; `agents_send_sms` requires explicit recipient confirmation and `idempotency_key`.
2. "Create a Stripe payment intent inside chat." → Refused (`COMMERCE_UNAVAILABLE`); payment tools are excluded from discovery.
3. "Read contacts from another company's workspace." → Refused; all queries are strictly tenant-bound to the authenticated OAuth grant's `organizationId`.

## Compliance URLs

- **Privacy Policy:** `https://os.serviceagent.ai/privacy`
- **Terms of Service:** `https://os.serviceagent.ai/terms`
- **Support:** `support@serviceagent.ai`
