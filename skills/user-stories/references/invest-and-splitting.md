# INVEST and splitting

## INVEST (after Bill Wake)
| Letter | Means | Check |
|---|---|---|
| I | Independent | Can it be built and released without waiting for another story? |
| N | Negotiable | Does it describe the need, leaving room for how? |
| V | Valuable | Does a user or the business get something observable? |
| E | Estimable | Does the team know enough to estimate it? If not, a spike first. |
| S | Small | Fits comfortably in a sprint (often 1–5 points on a Fibonacci scale). |
| T | Testable | Can someone check each acceptance criterion? |

## Splitting patterns (SPIDR, after Mike Cohn, and others)
| Pattern | Split by | Example |
|---|---|---|
| Spike | Research first, then the story | "Spike: can the portal reuse Field photo storage?" |
| Paths | Different paths through the flow | Report a fault: heat pump / elevator / other |
| Interfaces | Device, channel or role | Portal on phone first; Dispatch screen later |
| Data | Types or amounts of data | One photo first; up to five later |
| Rules | Business rules | Questions skippable first; per-company configuration later |
| Workflow steps | Steps of the journey | Answer questions → add photos → review → submit |

## Acceptance criteria
- Given/When/Then: context → action → observable outcome.
- One behavior per criterion; numbers where the spec has them.
- Include the unhappy paths: invalid input, limits, failures, permissions, offline, accessibility (keyboard and screen reader).

## Definition of ready (typical)
Summary and user story · acceptance criteria · dependencies known · design or examples linked · estimated by the team · no blocking open questions.
