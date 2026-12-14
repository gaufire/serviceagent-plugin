# ServiceAgent workspace connector

Use the hosted connector for an existing workspace. Use the separate developer
package to set up a website integration. The files here are candidates, not
evidence of marketplace availability or client compatibility.

## Hosted workspace (OAuth)

In a client that supports remote Streamable HTTP and OAuth, add
`https://process.serviceagent.ai/v1/mcp` once. Review the requested scopes and
workspace before consenting. Inspect the connected tool list before using it.
For example, try “List my ServiceAgent companies by name.” The server also
advertises writes; a read-only prompt does not restrict the grant.

Public metadata checked 2026-12-14:
[server card](https://process.serviceagent.ai/.well-known/mcp/server-card.json),
[resource](https://process.serviceagent.ai/.well-known/oauth-protected-resource),
[issuer](https://process.serviceagent.ai/.well-known/oauth-authorization-server).
The card advertised 12 tools including `leads_search`, `companies_list` and
`tasks_list`, and four distinct `ui://serviceagent/` references:

- `widget-calendar-preview` — `appointments_availability`, `booking_create`
- `voice-agent-studio` — `calls_list`
- `onboarding-wizard` — `analytics_kpis`
- `webhook-debugger` — `workflows_list`

These are metadata associations, not proof that resources load, render, or
enable configuration. Check live schemas, permissions, results, UI and text
fallback in each target client. Discovery is not an authenticated tool test.

## Developer setup (optional, separate)

The [npm package](https://www.npmjs.com/package/@serviceagent/mcp/v/1.5.0)
`@serviceagent/mcp@1.5.0` provides developer tooling for provisioning,
embeds, voice setup and knowledge management. To opt into local stdio, configure
`npx -y @serviceagent/mcp@1.5.0` separately after reviewing the package.
Its published code references the same four UI names plus `phone-routing`;
this is not a fifth hosted card reference or a rendering test. Installing it
does not grant hosted OAuth access. Check tool-specific prerequisites first.

The four [skills](skills/) are developer guides, not additional hosted tools.
The portable pair is `plugin.json` + `mcp.json`; `.mcp.json` is the HTTP
compatibility config. Host-specific directories are candidate metadata, not
standalone approved packages. `server.json` describes the remote registry
entry, `glama.json` names a maintainer, and `smithery.yaml` is developer stdio only.

## Review status

2026-12-11: password-only login reached consent in a dedicated QA workspace
with 5 synthetic contacts including Alex Rivera, 2 companies and 3 tasks.
This did not establish a completed OAuth grant, ongoing account access,
other fixtures, tool behavior, host tests, screenshots, compliance or approval.
Keep reviewer access out of source and archives. Reconfirm it privately before review.

See the platform gates and proposed tests:
[OpenAI](submissions/openai.md), [Claude](submissions/claude.md),
[Google](submissions/gemini.md), [Muse](submissions/muse.md),
[Grok and Cursor](submissions/grok-cursor.md). Verify current
[support](https://help.serviceagent.ai/), [privacy](https://serviceagent.ai/privacy)
and [terms](https://serviceagent.ai/terms) with the publisher.

## Validation and packaging

Python 3.9+ standard library, from this directory:

```sh
python3 -B -m unittest discover -s scripts -p 'test_*.py'
python3 -B scripts/validate.py
python3 -B scripts/validate.py --live
python3 -B scripts/validate.py --with-public-logo --openai-zip "$(mktemp -d)/serviceagent-candidate.zip"
```

Offline checks cover selected manifest contracts, review cases, skill headers,
packet evidence and common private-data mistakes; they are not full schema or
policy certification. `--live` adds public discovery checks only. Neither
mode signs in, invokes tools, submits a package or verifies approval.

The deterministic OpenAI ZIP excludes local servers, skills and reviewer notes.
`--with-public-logo` fetches the [publisher PNG](https://serviceagent.ai/logo/SA-Logo.png)
identified by the [Poppy document](https://serviceagent.ai/.well-known/poppy.json),
checks its SHA-256 and includes it as a candidate icon. Omit that flag for an
offline two-file draft. Its `mcp.json` adds the [OpenAI OAuth extension](https://developers.openai.com/plugins/deploy/submission)
only at packaging time because the [portable MCP schema](https://agent-plugins.org/schemas/1.0.0/mcp.schema.json)
disallows extra server fields. Use the portal's own validation for that
variant. The ZIP is a draft; icon approval, walkthrough, verified identity,
domain challenge, actual client tests and review attestations remain open.
