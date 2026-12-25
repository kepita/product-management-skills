# Health rules

| Finding | Default action | Note |
|---|---|---|
| Duplicate of done work | Close as duplicate, linking the done item | Tell the reporter |
| Duplicate in the backlog | Merge into the better-written one | Keep both sets of comments |
| Stale (no update for 90+ days) | Archive with a reason, or confirm with the requester | Archived isn't deleted: it can come back |
| Stuck (in progress, no update for 2+ weeks) | Ask what's blocking it; split or stop | A spike past its time-box needs a decision |
| Oversized (above 8 points) | Split before it enters a sprint | Hand off to `user-stories` |
| Unestimated near the top | Estimate in refinement | The team estimates, not the PO |
| No acceptance criteria near the top | Refine before planning | Use Given/When/Then |
| No epic | Attach to an epic or theme, or ask why it exists | |
| Priority inflation (over 30% at High or Highest) | Rank instead of labelling; reset labels | |

The top two sprints of the backlog should be ready; the rest can stay rough.
