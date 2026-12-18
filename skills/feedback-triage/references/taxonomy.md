# Feedback taxonomy

## Principles
- **Few tags:** 10–25 active tags for a product area. Merge rare tags into broader ones.
- **Problem, not solution:** "reminders not seen" rather than "SMS"; "can't find today's plan offline" rather than "export to Excel". The same problem can have several solutions.
- **Stable names:** reuse existing tags so trends stay comparable from month to month. Keep a short definition for each.
- **Kind of feedback:** a separate dimension: `bug`, `question`, `request`, `praise`, `churn-risk`. They lead to different actions (fix, document, consider, celebrate, escalate).

## Tag format
`area/problem`, e.g. `portal/reschedule-link-fails`, `notifications/reminders-not-seen`, `dispatch/map-slow`, `jobs/parts-unknown-before-visit`, `security/sso-required`, `pricing/too-expensive`.

## Rules of thumb
- One item can have one to three tags. If it needs more, it's probably several items.
- "Is this the same problem?" Two items share a tag if the same fix would satisfy both.
- Untagged is better than wrongly tagged: list items you can't place, and review them.
- Note the evidence type: observed bug versus stated wish.
