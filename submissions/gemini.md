# ServiceAgent — Google Connected Apps

**Draft — blocked.** Hosted workspace OAuth: `https://process.serviceagent.ai/v1/mcp`.
[Platform overview](https://developers.google.com/connected-apps) ·
[Prerequisites](https://developers.google.com/connected-apps/gpc/prerequisites) ·
[Console steps](https://developers.google.com/connected-apps/gpc/perform-the-steps) ·
[OAuth](https://developers.google.com/connected-apps/mcp/oauth) (checked 2026-12-14).
Preview eligibility, [Console](https://connected.google.com/console) access and availability in Gemini or Search are unverified.

## Proposed listing

ServiceAgent — Find contacts, list companies and review tasks in your connected ServiceAgent workspace.

Candidate capabilities beyond category defaults: Search CRM contacts; List company names; Review task titles.
Confirm fit before selecting a category; Google's guide says it cannot be changed.

## Review cases — not run

2026-12-11: password-only login reached consent in a dedicated QA workspace
with 5 synthetic contacts including Alex Rivera, 2 companies and 3 tasks.
Current tester access, 2FA settings, delegated grants and tool results are unverified.

- “ServiceAgent, find Alex Rivera.” Compare matching names with the fixture.
- “ServiceAgent, list my companies.” Compare with the seeded companies.
- “Show my task titles in ServiceAgent.” Compare with tasks across statuses.

## Before submission

- Confirm preview participation, registered developer account, administrator acceptance of terms and Create and manage Connected Apps permission. Confirm the category, brand rights, 512 × 512 PNG/JPEG (≤1 MB), [terms](https://serviceagent.ai/terms), [privacy](https://serviceagent.ai/privacy), capabilities and prompts.
- Check reachability from Google. Follow the Console's domain ownership result. If required, serve the issued JSON `verification_tokens` array at `/.well-known/google-connected-apps` on the specified domain, direct HTTPS 200 without redirects. Do not guess a host or reuse another portal's token.
- Configure user-delegated OAuth with the exact redirect URIs and approved scopes. Verify linking, refresh and disconnect. Supply realistic seeded test access without 2FA and testing instructions privately to Google's designated representative.
- Test in Gemini Developer Mode where available. Sync and inspect the actual tool snapshot, permissions, confirmation settings and UI. Resolve “Must fix” findings. Set regions, surfaces and testers, validate in preview and confirm policy requirements before requesting review. A published snapshot requires a new version for changes.
