# SaveALife CPR | Getting a booking onto the right course roster

Someone books a CPR class in Bookeo. The instructor needs that person on the Canadian Red Cross course roster. Those are two separate systems. I built the Python integration for SaveALife CPR and rewrote it when the Red Cross changed its portal in late 2025. [Client work on my portfolio](https://www.spragginsdesigns.xyz/work/independent#client-delivery)

## Follow one booking

Say two locations are running the same course on Saturday. The course name and date both look right, but only one roster belongs to the booking. Here’s how the integration handles the trip between the two systems.

| Step | What the integration does | Why it matters |
| --- | --- | --- |
| Receive the booking | Bookeo sends a webhook. An AWS Lambda worker fetches the booking details from Bookeo. | The webhook can be acknowledged while the worker handles registration. |
| Find the session | The worker looks up the Red Cross course using the course type, date and location. | The location distinguishes the two Saturday classes. |
| Register the participants | The worker looks up each participant and handles both existing and new contacts. | Someone taking a second class may already have a record. |
| Report the outcome | The worker writes the registration result back to the booking and emails a status report. | Staff can see the registration outcome from the booking they already use. |

## What broke

The portal changed both how software signed in and how it submitted registrations. Fixing login alone would still have left the instructor with an incomplete roster. I replaced the portal integration, kept the booking workflow intact, and checked course matching, booking verification and notifications as separate parts of the rewrite.

That’s the part of client work I like. A successful webhook tells me the booking reached my software. The result that matters to the client is whether the student made it onto the right roster.
