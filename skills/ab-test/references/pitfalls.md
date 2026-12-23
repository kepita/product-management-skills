# Pitfalls

| Pitfall | Why it's wrong | Do instead |
|---|---|---|
| Peeking and stopping early | Checking repeatedly and stopping on the first p < 0.05 inflates false positives far above 5% | Run the planned duration; use a sequential method only if planned up front |
| Ignoring a sample ratio mismatch | A broken split means the groups differ in ways you can't see; any metric difference may be caused by the bug | Treat the result as invalid; find the cause (assignment, delivery, logging), fix, rerun |
| Switching the primary metric | With enough metrics, something always moves by chance | Report the pre-registered metric; test the new one in a new test |
| Unplanned segments | Slicing until something is significant finds noise | Pre-register segments; treat others as ideas for a new test |
| Underpowered tests | A non-significant result can't distinguish "no effect" from "too small to see" | Plan the sample size; say "inconclusive", not "no effect" |
| Novelty effects | Users react to change itself; effects fade | Run at least one or two full weeks; check the trend over time |
| Wrong unit | Randomizing visits when the decision affects accounts mixes treatments | Randomize at the level where the change is experienced |
| Overlapping tests | Two tests on the same flow interfere | Coordinate, or make them mutually exclusive |
