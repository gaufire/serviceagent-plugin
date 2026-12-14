# ServiceAgent — Grok and Cursor

**Draft — blocked.** Hosted workspace OAuth: `https://process.serviceagent.ai/v1/mcp`.
Public sources checked 2026-12-14: [Grok submission form](https://grok.com/marketplace/submit-a-plugin)
and [Grok Build plugin reference](https://docs.grok.com/build/agents-window/reference/plugins).
No target installation, listing or publisher access has been established.

## Choose the route

- The Grok form accepts an MCP URL or public GitHub repository. It shows Grok Bot and Cursor, with Grok marked “Coming soon” at the time checked. Confirm available targets before selecting them.
- The Grok Build guide also links to [Cursor Marketplace publishing](https://cursor.com/marketplace/publish) for public repository submissions. Confirm whether the same listing is already covered before using another route.
- Proposed source: `https://github.com/gaufire/serviceagent-plugin`. Confirm the public revision actually contains this candidate. Root `plugin.json` + `mcp.json` are portable; `.cursor-plugin/plugin.json` points to `.mcp.json`. Test resolution and check for duplicate server registrations. Only the hosted connection is configured. The four setup guides reference separate developer tooling.

## Review cases — not run

2026-12-11: password-only login reached consent in a dedicated QA workspace
with 5 synthetic contacts including Alex Rivera, 2 companies and 3 tasks.
Neither local plugin use nor an in-app OAuth grant has been verified.

Proposed “What it does”: Find contacts, list companies and review tasks in a connected ServiceAgent workspace.

Proposed “How to test”: Connect the hosted server with authorized sample access.
Ask “Find Alex Rivera,” “List my companies,” then “Show my task titles.”
Compare the returned records with the current fixtures. Ask for a text-only
follow-up draft and inspect the trace for unintended changes.

## Before submission

- Confirm publisher identity, organization handle, work contact, approved square SVG/PNG logo URL on a background plate and publisher terms. Provide any reviewer access through an authorized private channel only.
- For repository review, check the public source, unique lowercase name, relative component paths, frontmatter, schema and setup instructions. Test install and OAuth, inspect actual scopes and exposed actions, and check UI and text fallback in every selected client.
- The Grok form requires a local **and** in-app working-test attestation. Offline validation and public discovery do not qualify. Do not attest until both are recorded.
