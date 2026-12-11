---
name: ai-receptionist-widget
description: Add a 24/7 AI receptionist chat widget with instant lead capture, knowledge-base grounding, and human inbox escalation to any React, Next.js, or HTML website.
---

# AI Receptionist Chat Widget Setup

Check which tools are connected before starting. The hosted connector provides workspace access. Developer setup tools from @serviceagent/mcp require a separate local installation. If a tool is unavailable, explain the manual step. Ask for confirmation before changing a workspace or running a setup command.

Use this skill when adding an AI receptionist or customer-support chat widget to a web application with zero-signup demo provisioning and production origin locking.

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
     <script src="https://cdn.serviceagent.ai/widget.js" async></script>
     ```
3. **Claim the workspace:**
   - Ask the owner to complete workspace verification in ServiceAgent. Keep all private credentials outside the chat and client bundle.
4. **Lock production origins:**
   - Configure allowed domains (`update_widget_allowed_domains`) before deploying to production because origin lock is enforced.

## Guardrails

- Use only the public widget key in client code.
- Verify the widget renders cleanly on both desktop and mobile viewports before marking setup done.
