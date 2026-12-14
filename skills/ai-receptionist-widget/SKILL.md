---
name: ai-receptionist-widget
description: Add a 24/7 AI receptionist chat widget with instant lead capture, knowledge-base grounding, and human inbox escalation to any React, Next.js, or HTML website.
---

# AI Receptionist Chat Widget Setup

Use this skill when adding an AI receptionist or customer-support chat widget to a web application. The MCP examples require the separate developer package `@serviceagent/mcp@1.5.0`, not the hosted workspace connection. Confirm provisioning and account changes with the user first.

## Fast Workflow

1. **Provision a demo widget (no signup required):**
   - Via CLI: `npx @serviceagent/cli add chat`
   - Via MCP (`@serviceagent/mcp`): call `create_project({ siteName, framework })` (omit `siteUrl` if unknown; never send an empty string).
2. **Drop in the embed:**
   - **Next.js / React:**
     ```tsx
     import { Chat } from '@serviceagent/react';
     export function SupportChat() {
       return <Chat />;
     }
     ```
   - **Plain HTML:**
     ```html
     <script>
       window.SAWidget = { config: { widgetKey: 'wid_xxxxx', apiUrl: 'https://process.serviceagent.ai' } };
     </script>
     <script src="https://process.serviceagent.ai/widget.js" async></script>
     ```
3. **Claim the workspace & write `.env`:**
   - Call `claim_workspace({ installToken, email })` and persist `SERVICEAGENT_API_KEY` plus `NEXT_PUBLIC_SERVICEAGENT_WIDGET_KEY`.
4. **Lock production origins:**
   - Configure allowed domains (`update_widget_allowed_domains`) before deploying to production because origin lock is enforced.

## Guardrails

- Never ship `SERVICEAGENT_API_KEY` in client bundles.
- Verify the widget renders cleanly on both desktop and mobile viewports before marking setup done.
