# ServiceAgent — OpenAI plugin directory

**Draft — blocked.** Hosted workspace OAuth only: `https://process.serviceagent.ai/v1/mcp`.
Follow the [submission guide](https://developers.openai.com/plugins/deploy/submission),
[package guide](https://developers.openai.com/plugins/build/plugins) and
[guidelines](https://developers.openai.com/plugins/plugin-guidelines) (checked 2026-12-14).
[Plugins dashboard](https://platform.openai.com/plugins) access is unverified.

## Proposed package

Use the [candidate builder](../README.md#validation-and-packaging), not a repository ZIP.
The two root files are `plugin.json` and an OpenAI-specific `mcp.json` with one
Streamable HTTP server and explicit OAuth authorization/token URLs, client mode
`cimd`. Metadata advertises CIMD; a successful OpenAI connection is unproven.
Do not ship the developer package, setup skills, compatibility overlays, reviewer
instructions or access details. With `--with-public-logo`, the draft includes
the publisher's 360 × 360 PNG as `assets/logo.png` for the listing and composer.
Confirm rights and suitability before using it.

## Review cases — not run

2026-12-11: password-only login reached consent in a dedicated QA workspace
with 5 synthetic contacts including Alex Rivera, 2 companies and 3 tasks.
No grant, tool execution, permissions, ongoing access or client rendering was verified.

The importable source is `extensions.com.openai.review.test_cases` in
[`plugin.json`](../plugin.json). Each result below is a target, not an observation.
Recheck fixtures, scopes, filters and pagination before recording results.

1. Find Alex Rivera by full name → `leads_search`; matching name only.
2. Search Rivera → `leads_search`; matching names including Alex Rivera.
3. List companies → `companies_list`; compare names with the two fixtures.
4. Review tasks → `tasks_list`; compare titles with the three fixtures, no status assumption.
5. Briefing → `companies_list` and `tasks_list`; separate lists without inferred links.

Negative targets: clarify an ambiguous contact without writing; decline a
request outside the authorized workspace without attempting it; draft a task
in text only. Check the trace for unintended calls or changes.

## Before submission

- Confirm verified developer identity, organization/project and owner or Apps Management Write permission. Check category, support, privacy, terms, icon, regions and current listing copy with the owner.
- Use the exact dashboard-issued domain challenge and eligible host (plain text, not JSON). Verify the OAuth round trip, scan the actual catalog, inspect tool annotations, scopes, UI, write effects and any commerce exposure. Resolve blocking findings. No commerce declaration is inferred from the public card.
- Provide current dedicated sample access privately in Review details, without OTP, interactive approvals or network restrictions. Run all five positive and three negative cases in the target clients. Check optional UI and fallback, and explain any iframes. Provide a reviewer-accessible video walkthrough and confirm release notes. Imported cases are read-only; edit and rebuild to correct them.
- Complete policy attestations only with authorization and evidence. Upload, review, approval and publication are distinct.
