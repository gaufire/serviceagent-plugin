# Meta Muse Verified Connector Submission Packet — ServiceAgent

- **Submission Portal:** `https://platform.muse.ai` (docs: `https://platform.muse.ai/docs`)
- **Primary Domain:** `https://serviceagent.ai`
- **Poppy 1.0 Discovery URL:** `https://serviceagent.ai/.well-known/poppy.json`
- **Apex PRM (RFC 9728):** `https://serviceagent.ai/.well-known/oauth-protected-resource`
- **OAuth 2.0 Issuer (RFC 8414):** `https://process.serviceagent.ai/.well-known/oauth-authorization-server`
- **Hosted MCP Endpoint (Streamable HTTP, `2026-07-28`):** `https://process.serviceagent.ai/v1/mcp`
- **OpenAPI 3.0 Spec:** `https://process.serviceagent.ai/openapi.json`

## Poppy 1.0 Protocol Verification

- `protocol_version`: `"1.0"`
- OAuth Client Authentication: OAuth CIMD (`client_id_metadata_document_supported: true`) + RFC 7523 `private_key_jwt` (`ES256` & `PS384`)
- Direct Sign-In: Supports omitted `resource` at `/authorize`, issuing single-resource audience-bound tokens (`https://process.serviceagent.ai/v1/mcp` or `https://serviceagent.ai`) on exchange/refresh and returning `400 invalid_target` for unserved resources.
- Scope Hints: All 44 scopes carry plain-language descriptions and explicit `scope_hints` (`changes: none|reversible|irreversible`, `personal_data: true|false`).
- RFC 6750 Challenges: Invalid/wrong-audience Bearer tokens return `401` with `WWW-Authenticate: Bearer realm="mcp", error="invalid_token", resource_metadata="https://process.serviceagent.ai/.well-known/oauth-protected-resource"`.
- Run before clicking Submit:
  ```bash
  node <poppy-kit>/validate/index.ts check https://serviceagent.ai --milestone foundation
  node <poppy-kit>/validate/index.ts check https://serviceagent.ai --milestone interfaces
  ```

## Dedicated Non-MFA Reviewer Account (Required for Ongoing Automated Checks)

- **Workspace Name:** `ServiceAgent Marketplace QA Workspace` (pre-seeded with 10 synthetic contacts, 3 companies, 5 follow-up tasks, 1 booking calendar with open slots, and sample voice call logs)
- **Reviewer Email:** `muse-reviewer@serviceagent.ai` (OWNER role, password-only login on `https://process.serviceagent.ai/authorize`, **zero SMS/email OTP, zero magic link, zero interactive MFA**)
- **Password Storage:** Stored in ServiceAgent 1Password vault (`Marketplace Reviewer Credentials → Meta Muse`); paste into the private Meta Muse review form only — never commit to git.
- **Liveness SLA:** Account stays active continuously for post-approval automated re-checks.

## Data Processing & Compliance Contacts

- **Privacy Policy:** `https://os.serviceagent.ai/privacy`
- **Terms of Service:** `https://os.serviceagent.ai/terms`
- **Support Contact:** `support@serviceagent.ai`
- **Security Contact:** `security@serviceagent.ai`

## Reviewer Test Prompts

1. *Read-only CRM lookup:* "Find the contact named Alex Rivera in my ServiceAgent workspace and list any open follow-up tasks." (`leads_search`, `tasks_list`)
2. *Read-only calendar slots:* "Check open appointment slots for tomorrow afternoon." (`appointments_availability`)
3. *Read-only call log review:* "Show my recent AI voice calls and summarize outcomes." (`calls_list`)
4. *Confirmation-gated write:* "Create a follow-up task to send an estimate to Alex Rivera tomorrow morning." (`tasks_create` — confirms details before write)
