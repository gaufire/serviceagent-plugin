---
name: booking-calendar-agent
description: Embed an appointment booking calendar and enable AI agents to check real-time slot availability and book idempotent appointments for service businesses.
---

# Booking Calendar & AI Scheduling Agent

Use only the ServiceAgent connector included in this plugin. Check the connected workspace and permissions. If a tool is missing, explain the manual steps in ServiceAgent. Get confirmation before changing anything.

Use this skill when adding self-serve appointment scheduling to a website or enabling AI agents to inspect open time slots and book appointments safely without duplicate bookings.

## Website Embed Setup

1. Choose a calendar in ServiceAgent and copy its public booking key from its embed settings. Confirm the time zone.
2. Render the booking component:
   ```tsx
   import { CalendarBooking } from '@serviceagent/react';
   export function BookPage() {
     return <CalendarBooking bookingKey={"YOUR_PUBLIC_BOOKING_KEY"} />;
   }
   ```

## Scheduling

1. Use `appointments_availability` or `calendar_get_slots` to find real openings. Give times in the calendar’s time zone and confirm the chosen slot.
2. Check the calendar, service, customer and contact details with the user. Obtain explicit approval before using `booking_create`.
3. Use one idempotency key per confirmed intent. Reuse the same key and payload on a safe retry. Reconcile uncertain results before retrying and only report success when the booking is confirmed.
