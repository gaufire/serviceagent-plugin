---
name: booking-calendar-agent
description: Embed an appointment booking calendar and enable AI agents to check real-time slot availability and book idempotent appointments for service businesses.
---

# Booking Calendar & AI Scheduling Agent

Use this skill when adding self-serve appointment scheduling to a website or enabling AI agents to inspect open time slots and book appointments safely without duplicate bookings.

## Website Embed Setup

1. Scaffold via CLI (`npx @serviceagent/cli add calendar`) or use the separate developer package `@serviceagent/mcp@1.5.0` (`add_calendar({ bookingKey })`). Neither is installed by the hosted connection.
2. Render the booking component:
   ```tsx
   import { CalendarBooking } from '@serviceagent/react';
   export function BookPage() {
     return <CalendarBooking bookingKey={process.env.NEXT_PUBLIC_SERVICEAGENT_BOOKING_KEY!} />;
   }
   ```

## Agent Booking API & MCP Rules

- **Inspect slots (read-only):** `GET https://process.serviceagent.ai/v1/public/book/:bookingKey/slots` or hosted MCP `appointments_availability`. For hosted tools, check the connected catalog, input schema and permissions first.
- **Book appointment (idempotent):** `POST https://process.serviceagent.ai/v1/public/book/:bookingKey/appointments` with a mandatory `Idempotency-Key` header (UUID per user-confirmed booking intent), or hosted MCP `booking_create`.
- **Verify ownership:** Never substitute a foreign `bookingKey`; confirm service name, timezone, and customer email/phone with the user before submitting the mutation.
- **Retry safely:** Reuse the exact same `Idempotency-Key` and payload on transient failures; never invent a second key to bypass an error.
