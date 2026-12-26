<!-- Fictional. Space: ENG · Page: INC-2027-003 post-mortem (draft) · Author: Karel Visser · Wed 20 Jan 2027 -->

# INC-2027-003 post-mortem (draft, blameless)

## Root cause
A schema migration for the guided-intake photo service ran at 07:31 instead of 02:30, because the job scheduler runs in UTC and the job was entered in CET. The migration took locks on the visits table, which Dispatch and the Portal use for every request.

## Contributing factors
- No guard that blocks migrations on the primary database during business hours.
- Migrations aren't tested against production-sized data; on staging this one took 40 seconds.
- The first status-page update came 56 minutes after the alert, and named the wrong cause.
- Nobody owned customer communication during the incident.

## What went well
- Offline mode kept technicians working.
- Cause identified within 28 minutes of declaring the incident.

## Actions
| Action | Owner | Due |
|---|---|---|
| Scheduler runs in Europe/Amsterdam time; migrations blocked 06:00–22:00 on the primary | Karel Visser | 29 Jan |
| Load-test migrations on a production-size copy | Platform | [TBD] |
| Status page: first update within 15 minutes, by a named communications lead | [TBD] | [TBD] |
| Incident-comms templates for customers and execs | [TBD] | [TBD] |
