# ServiceAgent Plugin — Multi-Host MCP Connector, MCP Apps & Agent Skills

Official multi-host plugin repository for **ServiceAgent** — giving Claude, ChatGPT, Codex, Gemini, Meta Muse, Grok, Cursor / Grok Build, and VS Code native access to ServiceAgent's hosted MCP `2026-07-28` server, 5 SEP-1865 MCP Apps (`ui://`), and unbranded problem-named Agent Skills.

## Endpoints & Protocols

- **Hosted MCP Server (Streamable HTTP, MCP `2026-07-28`):** `https://process.serviceagent.ai/v1/mcp`
- **OAuth 2.0 AS Metadata (CIMD + `private_key_jwt` ES256/PS384 + PKCE):** `https://process.serviceagent.ai/.well-known/oauth-authorization-server`
- **OAuth PRM:** `https://process.serviceagent.ai/.well-known/oauth-protected-resource`
- **OpenAPI 3.0 Spec:** `https://process.serviceagent.ai/openapi.json`
- **Poppy 1.0 Discovery:** `https://serviceagent.ai/.well-known/poppy.json` & `https://os.serviceagent.ai/.well-known/poppy.json`
- **Developer Scaffolder MCP (stdio / HTTP):** `npx -y @serviceagent/mcp`

## SEP-1865 MCP Apps (`text/html;profile=mcp-app`)

1. `ui://serviceagent/onboarding-wizard` — 5-pillar install checklist + 1-click copy embed snippet
2. `ui://serviceagent/voice-agent-studio` — side-by-side prompt, dry-run transcript, readiness gates, explicit Publish confirmation
3. `ui://serviceagent/phone-routing` — owned numbers → agent routing map + replacement preview
4. `ui://serviceagent/widget-calendar-preview` — visual chat & booking mockup + KB coverage pills + embed code
5. `ui://serviceagent/webhook-debugger` — subscribed events table + delivery status card

## Unbranded Problem-Named Skills (`skills.sh` & ClawHub)

```bash
npx skills add gaufire/serviceagent-plugin
```

- `skills/ai-receptionist-widget` — Embed a 24/7 AI chat receptionist with lead capture & origin lock
- `skills/booking-calendar-agent` — Self-serve booking calendar + idempotent AI appointment booking
- `skills/customer-support-voice-agent` — Safe draft → dry-run → readiness → publish → phone routing lifecycle
- `skills/website-chat-and-kb-setup` — Website KB crawl, deterministic CI sync, and gap auditing

## Validation

```bash
python3 scripts/validate.py          # Offline manifest & skill validation
python3 scripts/validate.py --live   # Also probes live MCP 2026-07-28 & OAuth CIMD endpoints
```

## Multi-Host Manifests

- `.claude-plugin/` (Claude Code / Claude Desktop / Claude Marketplace)
- `.cursor-plugin/` (Cursor / Grok Build Marketplace)
- `.codex-plugin/` (OpenAI Codex / ChatGPT Plugin Directory)
- `.vscode-plugin/` (VS Code / GitHub Copilot)
- `server.json` (Official MCP Registry), `glama.json` (Glama), `smithery.yaml` (Smithery)
- `submissions/` — Tier 1 marketplace submission packets (`muse.md`, `gemini.md`, `claude.md`, `openai.md`, `grok-cursor.md`)
