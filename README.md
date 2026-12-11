# ServiceAgent for Claude

Connect your ServiceAgent workspace with OAuth. Choose ServiceAgent in Claude’s connector settings, sign in and review the requested permissions. This plugin uses one hosted connector, declared in the plugin manifest. The four skills use that connection or guide you through ServiceAgent settings.

## Try it

- Find a customer by name and list their open follow-up tasks.
- Check tomorrow afternoon’s availability in the calendar’s time zone.
- Review recent call outcomes and draft a follow-up task for approval.

Confirm the workspace and customer before making changes. Get explicit approval for the specific action, recipient and content before sending a message, making a call or creating a booking. Never put credentials in a chat.

## Calls and privacy

The outbound calling tool (`agents_start_call`) places an AI call on the user’s behalf. Before dialing, ServiceAgent checks the published voice agent. The first spoken line identifies the AI, names the business it represents and tells the recipient that the call is being recorded and transcribed. The tool blocks new calls without this disclosure. For the workspace Example Plumbing, the required line is:

> Hi, I'm an AI assistant calling on behalf of Example Plumbing. This call is being recorded and transcribed.

In ServiceAgent, open the voice agent’s Actions → Recording & call data. Use the exact workspace name in place of Example Plumbing, enable recording, remove alternate greetings and publish the agent. Confirm the recipient has given any required prior consent. A spoken notice does not establish consent. If someone declines, end the call and do not call again. Do not use workflows or another channel to bypass a blocked call.

`calls_list` reads existing workspace call records. It does not start a recording or monitor a live conversation. Use only records you are authorized to access. The workspace retains customer records according to its policies.

[Support](https://help.serviceagent.ai/) · [Privacy](https://os.serviceagent.ai/privacy) · [Terms](https://os.serviceagent.ai/terms)
