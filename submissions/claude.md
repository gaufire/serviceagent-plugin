# Anthropic Claude Directory & Marketplace Submission Packet — ServiceAgent

- **Submission Portal:** `https://claude.ai/directory/manage`
- **Track:** Plugin Bundle (Remote MCP Connector + 4 Agent Skills + 5 SEP-1865 MCP Apps `ui://`)
- **Plugin Repository:** `https://github.com/gaufire/serviceagent-plugin` (`.claude-plugin/plugin.json` & `.claude-plugin/marketplace.json`)
- **Hosted Streamable HTTP MCP Endpoint:** `https://process.serviceagent.ai/v1/mcp`
- **OAuth 2.0 Authorization Endpoint:** `https://process.serviceagent.ai/authorize`
- **OAuth 2.0 Token Endpoint:** `https://process.serviceagent.ai/v1/mcp/oauth2/token`
- **DCR Endpoint (legacy compatibility):** `https://process.serviceagent.ai/v1/oauth2/register`
- **OAuth CIMD + `private_key_jwt`:** Supported (`ES256`, `PS384`)

## MCP Apps Included (`text/html;profile=mcp-app`, strict CSP, zero `innerHTML`)

1. `ui://serviceagent/onboarding-wizard` — 5-pillar install checklist + 1-click copy embed snippet
2. `ui://serviceagent/voice-agent-studio` — prompt + dry-run transcript + readiness checklist + explicit Publish confirmation
3. `ui://serviceagent/phone-routing` — owned numbers → agent routing map + before/after replacement preview
4. `ui://serviceagent/widget-calendar-preview` — visual chat & booking mockup + KB source pills + copyable code
5. `ui://serviceagent/webhook-debugger` — subscribed events table + delivery status card

## Dedicated Non-MFA Reviewer Account

- **Reviewer Email:** `claude-reviewer@serviceagent.ai` (OWNER role, password-only login, zero MFA/OTP)
- **Workspace:** `ServiceAgent Marketplace QA Workspace` (pre-seeded synthetic CRM contacts, tasks, appointments, calls)
- **Credentials Vault:** 1Password (`Marketplace Reviewer Credentials → Anthropic Claude`)

## Demo Prompts & Expected Behavior

1. **Read-only workspace overview:** "Search my ServiceAgent contacts for 'Rivera', list open follow-up tasks, and show this week's KPIs." → invokes `leads_search`, `tasks_list`, `analytics_kpis` (all `readOnlyHint: true`).
2. **Calendar availability:** "Check open booking slots for tomorrow." → invokes `appointments_availability` and renders `ui://serviceagent/widget-calendar-preview`.
3. **Call history audit:** "Summarize our recent AI receptionist calls." → invokes `calls_list` and renders `ui://serviceagent/voice-agent-studio`.
4. **Safe mutation with confirmation:** "Create a follow-up task to call Alex Rivera tomorrow at 10 AM." → confirms task details with the user before calling `tasks_create`.

## Compliance URLs

- **Privacy Policy:** `https://os.serviceagent.ai/privacy`
- **Terms of Service:** `https://os.serviceagent.ai/terms`
- **Support:** `support@serviceagent.ai`
- **Security:** `security@serviceagent.ai`
