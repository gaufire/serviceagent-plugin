---
name: booking-calendar-agent
description: Embed an appointment booking calendar and enable AI agents to check real-time slot availability and book idempotent appointments for service businesses.
---

# Booking Calendar & AI Scheduling Agent

Check which tools are connected before starting. The hosted connector provides workspace access. Developer setup tools from @serviceagent/mcp require a separate local installation. If a tool is unavailable, explain the manual step. Ask for confirmation before changing a workspace or running a setup command.

Use this skill when adding self-serve appointment scheduling to a website or enabling AI agents to inspect open time slots and book appointments safely without duplicate bookings.

## Website Embed Setup

1. Scaffold via CLI (`npx @serviceagent/cli add calendar`) or fetch embed snippets via `@serviceagent/mcp` (`add_calendar({ bookingKey })`).
2. Render the booking component:
   ```tsx
   import { CalendarBooking } from '@serviceagent/react';
   export function BookPage() {
     return <CalendarBooking bookingKey={"YOUR_PUBLIC_BOOKING_KEY"} />;
   }
   ```

## Agent Booking API & MCP Rules

- **Inspect slots (read-only):** `GET https://process.serviceagent.ai/v1/public/book/:bookingKey/slots` or hosted MCP `appointments_availability` / `calendar_get_slots`.
- **Book appointment (idempotent):** `POST https://process.serviceagent.ai/v1/public/book/:bookingKey/appointments` with a mandatory `Idempotency-Key` header (UUID per user-confirmed booking intent), or hosted MCP `booking_create`.
- **Verify ownership:** Never substitute a foreign `bookingKey`; confirm service name, timezone, and customer email/phone with the user before submitting the mutation.
- **Retry safely:** Reuse the exact same `Idempotency-Key` and payload on transient failures; never invent a second key to bypass an error.
