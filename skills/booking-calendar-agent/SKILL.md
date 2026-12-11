---
name: booking-calendar-agent
description: Find available appointments in ServiceAgent and confirm bookings without creating duplicates.
---

# Appointment scheduling

Use only the included ServiceAgent connector. Confirm the workspace, calendar, service, duration and time zone. If a required permission is missing, guide the user to the calendar in ServiceAgent.

1. Check real openings with `appointments_availability` or `calendar_get_slots`. Present available times with the date and time zone. Never infer availability from business hours.
2. Before booking, repeat the chosen time, calendar, service and customer details and ask for explicit approval. A request for availability alone never authorizes a booking.
3. Recheck the slot. If it has gone, offer fresh options. If it is still open and the user approved the details, use the available booking action once.
4. Keep one idempotency key per confirmed booking. If the result is uncertain, check for the appointment before retrying. Reuse the same key and details for the same intent. Report success only after receiving confirmation.
