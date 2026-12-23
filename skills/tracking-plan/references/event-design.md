# Event design

## Naming
- `object_action`, snake_case, past tense: `reschedule_confirmed`, `intake_photo_added`.
- The object is the thing (reschedule, intake, photo, job); the action is what happened (viewed, started, completed, failed).
- One name, one meaning. If two different actions share a name, split them (e.g. `reschedule_confirmed` by the end customer versus `dispatcher_reschedule_confirmed`), or add an `actor` property and document it.

## Triggers
Write the exact moment: "fires when the server has stored the new slot", not "when the customer reschedules". Prefer server-side for business outcomes (more reliable), client-side for interface interactions.

## Properties
| Kind | Examples |
|---|---|
| Join and segment keys | `customer_company_id`, `visit_id`, `job_id`, `plan` |
| Context | `step`, `installation_type`, `source` (portal, dispatch) |
| Outcome details | `photo_count`, `questions_answered`, `hours_before_visit` |

Never: names, email addresses, phone numbers, street addresses, IP addresses, free-text answers.

## Funnels
For a funnel, track the start, each meaningful step, success and abandonment (with the last step reached). That's often four or five events, not twenty.
