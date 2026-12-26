<!-- Fictional. Space: ENG · Page: INC-2027-003 timeline (on-call notes) · Incident commander: Karel Visser · Last updated: Tue 19 Jan 2027, 11:05 CET -->

# INC-2027-003: Dispatch and Portal slow and unavailable, Tuesday 19 January 2027

> Fictional test data. Times are CET.

| Time | What happened |
|---|---|
| 07:31 | A database migration for the guided-intake photo service starts on the production primary database. It was meant to run at 02:30; the job scheduler was set to UTC, and the job was entered as 06:30. |
| 07:38 | Table locks build up. Dispatch board and Portal requests slow down; errors start. |
| 07:44 | Latency alert fires; Ben Okafor (on call) is paged. |
| 07:52 | SEV1 declared. Karel Visser is incident commander. |
| 08:20 | Cause identified: the migration holds locks on the visits table. |
| 08:31 | Migration cancelled. Errors drop but stay around 3–7%. |
| 08:40 | **First status-page update** (see drafts). |
| 08:55 | Failover to the replica to clear remaining locks: Dispatch and Portal fully unavailable for 6 minutes. |
| 09:01 | Service back on the new primary. |
| 09:30 | Errors and latency back to normal. Monitoring. |
| 10:15 | Resolved. |

## Impact (first estimates, 10:40)
- Dispatchers at all customers couldn't plan or replan the morning; about 3,100 visits were planned for that morning.
- Kestrel Field kept working thanks to offline mode; job updates synced after 09:01.
- Portal: 412 end-customer reschedule attempts failed with an error between 07:40 and 09:01. No data was lost.
- First-visit-on-schedule rate on 19 January: 74.2% (December average 81.9%).
- Enterprise customers with a 99.9% availability SLA: 22. Calls and tickets: Climatech (escalated to their account owner), Liftgroep Oost, Noordzee Liftservice, and 64 support tickets by 10:30.

## Not yet decided
- Whether the 08:31–08:55 period counts as "unavailable" under the SLA definition.
- Who sends the customer email, and when.
