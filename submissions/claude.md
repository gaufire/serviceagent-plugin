# ServiceAgent — Claude directory

**Draft — blocked.** Hosted workspace OAuth: `https://process.serviceagent.ai/v1/mcp`.
See Anthropic's [connector checklist](https://claude.com/docs/connectors/building/submission)
and [plugin instructions](https://claude.com/docs/plugins/submit) (checked 2026-12-14).
[Developer portal](https://claude.ai/directory/manage) eligibility and access remain unverified.

## Choose the entry

- **MCP connector:** submit the HTTPS server separately. Proposed one-liner:
  “Find contacts, list companies and review tasks in a connected ServiceAgent workspace.”
  The public card advertises both reads and writes. Inspect the actual authorized catalog before describing access.
- **Plugin:** separate repository review for the connector configuration and four setup guides. The guides reference separately installed developer tooling; the hosted server does not install it. Confirm a connected GitHub account with push access, candidate revision, source-sharing authority and public visibility before listing. A local marketplace file is not an Anthropic listing.

## Review cases — not run

2026-12-11: password-only login reached consent in a dedicated QA workspace
with 5 synthetic contacts including Alex Rivera, 2 companies and 3 tasks.
No completed grant or Claude tool results were established.

After authorized setup in Claude, try “Find Alex Rivera in ServiceAgent”
(`leads_search`), “List my ServiceAgent companies” (`companies_list`) and
“Show my ServiceAgent task titles” (`tasks_list`). Compare with the current
fixtures and record unexpected effects. These reads cannot prove other tools work.

## Before submission

- Confirm paid plan, organization permissions, directory terms and current support contact. Supply documentation, privacy policy, icon, listing slug, use cases, prerequisites, categories, company details and review contact.
- Verify OAuth with Claude. Inspect titles and `readOnlyHint` or `destructiveHint` on every exposed tool. Test each in Claude as a custom connector using approved, isolated data and side-effect controls. Do not confirm Test & launch prematurely.
- If submitting an MCP App, supply **3–5 real PNG screenshots**, at least **1000 px wide**, cropped to the app response, with each prompt supplied separately. Check link origins, UI rendering and text fallback. No screenshots or rendered responses are established.
- Arrange any requested reviewer access privately. Validate the exact plugin source independently if pursuing both tracks.
