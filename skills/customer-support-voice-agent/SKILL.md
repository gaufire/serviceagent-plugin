---
name: customer-support-voice-agent
description: Create, dry-run, readiness-check, publish, and route phone numbers for 24/7 AI customer support and receptionist voice agents using safe staged verification.
---

# Customer Support Voice Agent Lifecycle

Check which tools are connected before starting. The hosted connector provides workspace access. Developer setup tools from @serviceagent/mcp require a separate local installation. If a tool is unavailable, explain the manual step. Ask for confirmation before changing a workspace or running a setup command.

Use this skill when designing, testing, and publishing a 24/7 AI voice agent for inbound customer support or appointment booking, or connecting browser voice sessions.

## Safe Launch Sequence

1. **Create or update draft:** Call `create_voice_agent` (or `update_voice_agent_prompt`) with clear persona instructions, greeting, escalation rules, and minimal required tool scopes.
2. **Rehearse in text first:** Run `dry_run_voice_agent` with realistic customer objections and edge cases. Remember dry-run tests LLM reasoning and tool selection, not live speech audio.
3. **Run readiness gates:** Call `get_voice_agent_readiness` and resolve every blocking issue (including managed telephony workspace setup via `connect_voice_workspace` if missing).
4. **Confirm before publishing:** Present the prompt summary and readiness pass status to the user, get explicit confirmation, then call `publish_voice_agent`.
5. **Inspect before rebinding phone numbers:** Call `list_phone_numbers` first, display the current vs. new agent routing diff to the user, and confirm before calling `assign_phone_number_to_agent`.

## Browser vs. Telephony Endpoints

- Browser voice sessions: `POST https://process.serviceagent.ai/v1/aiva/sessions` (JWT-authenticated) → connect to `/v1/aiva/realtime?token=...` and send `{ "type": "audio", "data": "<base64>" }`.
- Telephony Media Streams (Twilio only): `wss://process.serviceagent.ai/v1/voice/stream`.
- Never commit signed session tokens or WebSocket URLs to source control.
