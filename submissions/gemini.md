# Google Gemini & Search Connected Apps Submission Packet — ServiceAgent

- **Submission Console:** `https://connected.google.com/console`
- **Connector Display Name:** `ServiceAgent`
- **Short Tagline:** `24/7 AI receptionist, calendar booking, voice agents & CRM for service businesses`
- **Hosted MCP Endpoint (Streamable HTTP, `2026-07-28` + `2025-11-25`):** `https://process.serviceagent.ai/v1/mcp`
- **OAuth 2.0 Discovery:** `https://process.serviceagent.ai/.well-known/oauth-authorization-server`
- **Protected Resource Metadata:** `https://process.serviceagent.ai/.well-known/oauth-protected-resource`
- **Domain Verification File:** Place Google's issued challenge token at `https://serviceagent.ai/.well-known/google-connected-apps` (and `https://os.serviceagent.ai/.well-known/google-connected-apps`).

## Pre-Submission Gemini Developer Mode Checklist

1. Enable Gemini Developer Mode and connect `https://process.serviceagent.ai/v1/mcp` via OAuth 2.0 PKCE.
2. Verify unauthenticated `server/discover` returns `200` (`resultType: "complete"`, `supportedVersions: ["2026-07-28", "2025-11-25", "2025-06-18"]`).
3. Verify read-only queries (`leads_search`, `appointments_availability`, `tasks_list`, `calls_list`, `analytics_kpis`) execute without side effects.
4. Verify write/external actions (`emails_send`, `agents_send_sms`, `booking_create`) surface explicit confirmation prompts and honor `idempotency_key`.

## Dedicated Non-MFA Reviewer Account

- **Reviewer Email:** `gemini-reviewer@serviceagent.ai` (OWNER role, password-only login, no MFA/OTP)
- **Workspace:** `ServiceAgent Marketplace QA Workspace` (pre-seeded synthetic CRM, calendar, tasks, and call logs)
- **Credentials Vault:** 1Password (`Marketplace Reviewer Credentials → Google Gemini`)

## Compliance & Support

- **Website:** `https://serviceagent.ai`
- **Documentation:** `https://docs.serviceagent.ai`
- **Privacy Policy:** `https://os.serviceagent.ai/privacy`
- **Terms of Service:** `https://os.serviceagent.ai/terms`
- **Support:** `support@serviceagent.ai`
