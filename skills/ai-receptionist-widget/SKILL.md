---
name: ai-receptionist-widget
description: Add a 24/7 AI receptionist chat widget with instant lead capture, knowledge-base grounding, and human inbox escalation to any React, Next.js, or HTML website.
---

# AI Receptionist Chat Widget Setup

Use only the ServiceAgent connector included in this plugin. Check the connected workspace and permissions. If a tool is missing, explain the manual steps in ServiceAgent. Get confirmation before changing anything.

Use this skill when adding an AI receptionist or customer-support chat widget to a web application with production origin locking.

## Fast Workflow

1. **Choose the widget.** In ServiceAgent, select the website chat widget and copy its public widget key and installation snippet. Keep private credentials out of the website.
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
3. **Verify the workspace:**
   - Ask the owner to complete workspace verification in ServiceAgent. Keep all private credentials outside the chat and client bundle.
4. **Lock production origins:**
   - Configure allowed domains in the widget settings before deploying to production because origin lock is enforced.

## Guardrails

- Use only the public widget key in client code.
- Verify the widget renders cleanly on both desktop and mobile viewports before marking setup done.
