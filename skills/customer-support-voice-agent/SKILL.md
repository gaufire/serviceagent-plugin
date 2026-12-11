---
name: customer-support-voice-agent
description: Prepare an AI receptionist, verify the spoken AI and recording disclosure, and place a confirmed business call through ServiceAgent.
---

# Customer support voice agent

Use only the ServiceAgent connector included in this plugin. Check the connected workspace and permissions. If a tool is missing, explain the manual steps in ServiceAgent. Get confirmation before changing anything.

## Before a call

1. Review the agent in ServiceAgent. Confirm the correct business, escalation route and business hours. Draft concise responses to a typical support request and a request for a human. Keep private account information out of the greeting.
2. In Actions → Recording & call data, set the spoken notice exactly as below, replacing Example Plumbing with the exact workspace name. Enable recording, remove greeting variants and have the owner review and publish the agent.

   > Hi, I'm an AI assistant calling on behalf of Example Plumbing. This call is being recorded and transcribed.

3. Rehearse with synthetic examples. Confirm that the opening identifies the caller as AI on behalf of the business and announces recording and transcription before conversation. A text rehearsal cannot verify audio.
4. Ask for explicit approval of the recipient, phone number, purpose and agent. Verify required prior consent and respect opt-outs and calling hours. A recording notice alone is not consent. If consent is uncertain, stop.

## Placing an approved call

Use `agents_start_call` only for the confirmed outbound call. Each call begins by identifying the AI on the user's behalf and notifying the recipient of recording and transcription. ServiceAgent blocks calls without the required published opening. If blocked, explain how to correct the disclosure. Never bypass that safeguard. End the call if the recipient declines.

Use one stable idempotency key per call. Report acceptance as queued until the provider confirms the outcome. Check `calls_list` for the result before considering any retry. Never infer that a person answered from a queued request.
