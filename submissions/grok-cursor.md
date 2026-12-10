# xAI Grok Bot & Cursor / Grok Build Marketplace Submission Packet — ServiceAgent

Submit **BOTH** routes from this single repository (`https://github.com/gaufire/serviceagent-plugin`):

1. **Route 1 — xAI Grok Bot & Grok Build:** `https://grok.com/marketplace/submit-a-plugin`
2. **Route 2 — Cursor / Grok Build Marketplace:** `https://cursor.com/marketplace/publish`

## Repository & Manifest Details

- **Public Open-Source Repo:** `https://github.com/gaufire/serviceagent-plugin` (MIT License)
- **Cursor / Grok Build Manifest:** `.cursor-plugin/plugin.json`
- **Root MCP Config:** `.mcp.json`
- **Hosted Remote MCP URL (`2026-07-28`):** `https://process.serviceagent.ai/v1/mcp`
- **Local Developer Scaffolder MCP:** `npx -y @serviceagent/mcp`
- **Bundled Unbranded Problem-Named Skills (4):**
  - `skills/ai-receptionist-widget`
  - `skills/booking-calendar-agent`
  - `skills/customer-support-voice-agent`
  - `skills/website-chat-and-kb-setup`
- **SEP-1865 MCP Apps (5):**
  - `ui://serviceagent/onboarding-wizard`
  - `ui://serviceagent/voice-agent-studio`
  - `ui://serviceagent/phone-routing`
  - `ui://serviceagent/widget-calendar-preview`
  - `ui://serviceagent/webhook-debugger`

## Dedicated Non-MFA Reviewer Account

- **Reviewer Email:** `grok-cursor-reviewer@serviceagent.ai` (OWNER role, password-only login, zero MFA/OTP)
- **Workspace:** `ServiceAgent Marketplace QA Workspace` (pre-seeded synthetic contacts, calendar booking config, tasks, calls, and workflows)
- **Credentials Vault:** 1Password (`Marketplace Reviewer Credentials → Grok & Cursor`)

## Verification Commands for Reviewers

```bash
python3 scripts/validate.py --live
```

## Compliance & Support

- **Website:** `https://serviceagent.ai`
- **Documentation:** `https://docs.serviceagent.ai`
- **Privacy Policy:** `https://os.serviceagent.ai/privacy`
- **Terms of Service:** `https://os.serviceagent.ai/terms`
- **Support:** `support@serviceagent.ai`
- **Security:** `security@serviceagent.ai`
