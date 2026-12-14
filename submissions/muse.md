# ServiceAgent — Muse connector

**Draft — blocked.** Hosted workspace OAuth: `https://process.serviceagent.ai/v1/mcp`.
[Muse Connector Platform](https://platform.muse.ai/) · [guidelines, especially sections 3 and 5](https://platform.muse.ai/docs)
· [policies](https://platform.muse.ai/policies) (guidelines checked 2026-12-14).
No intake access, verification or listing is established.

## Proposed scope

For service teams with an existing workspace, request contact, company and
task information in one conversation instead of switching between CRM views.
Confirm eligible plans, account restrictions, regions and the full authorized
tool set before claiming coverage.

The [Poppy document](https://serviceagent.ai/.well-known/poppy.json),
[resource metadata](https://serviceagent.ai/.well-known/oauth-protected-resource)
and [authorization metadata](https://process.serviceagent.ai/.well-known/oauth-authorization-server)
are discovery inputs, not proof of direct sign-in, token handling, protocol
conformance or Muse acceptance.

## Review cases — not run

2026-12-11: password-only login reached consent in a dedicated QA workspace
with 5 synthetic contacts including Alex Rivera, 2 companies and 3 tasks.
Ongoing unattended access, permissions, completed OAuth and tool execution are unverified.

Ask “Find Alex Rivera,” “List my companies” and “Show my task titles.”
Compare names and titles against the current fixture. Request a text-only draft;
check for unintended changes. These cases do not cover every advertised action.

## Before submission

- Supply business verification, authority, brand assets, accepted terms, support and security contacts and a maintenance owner. Reconcile collection, purpose, protection, sharing, retention and deletion with actual practices and the [privacy policy](https://serviceagent.ai/privacy).
- Document the environment, OAuth setup, scopes and each submitted tool's inputs, outputs, permissions, read/write and sensitive-write classification, effects, status handling, errors and rate limits. Confirm which actions are safe to expose. Provide no-charge testing instructions if transaction tools apply.
- Prepare the requested demo and private access instructions. Muse requires a dedicated test account covering **every submitted tool and use case**, without SMS, email codes, magic links, interactive MFA or developer intervention. Establish ongoing ownership and rechecks throughout review and availability. The historical login is not this assurance.
- Verify the authorized flow in Muse, including any UI, fallback and approval steps, before making attestations. Provide integration details only via the platform's secure intake.
