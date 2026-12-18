#!/usr/bin/env python3
"""Read out an assumption test against its threshold, or plan how big it must be.

Discovery tests (fake doors, smoke tests, concierge pilots, "would you pay" asks, prototype
tasks) usually measure a rate: successes out of trials. Small samples are noisy, so the
verdict uses a confidence interval (Wilson score):

  pass          the whole interval is at or above the threshold
  fail          the whole interval is below the threshold
  inconclusive  the interval straddles the threshold: get more data or change the test

Commands
  readout  --successes 18 --trials 120 --threshold 0.10 [--confidence 0.90]
  plan     --expected 0.20 --threshold 0.10 [--confidence 0.90]
           smallest number of trials for which the expected rate would clear the threshold

Several tests at once: readout --csv tests.csv with columns name,successes,trials,threshold.
Standard library only; deterministic.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from collections import OrderedDict
from statistics import NormalDist


def z_value(confidence: float) -> float:
    if not 0.5 < confidence < 1:
        raise ValueError("confidence must be between 0.5 and 1")
    return NormalDist().inv_cdf(1 - (1 - confidence) / 2)


def wilson(successes: int, trials: int, confidence: float = 0.9) -> tuple[float, float]:
    if trials <= 0:
        raise ValueError("trials must be positive")
    if not 0 <= successes <= trials:
        raise ValueError("successes must be between 0 and trials")
    return wilson_rate(successes / trials, trials, confidence)


def wilson_rate(p: float, trials: int, confidence: float = 0.9) -> tuple[float, float]:
    """Wilson interval for an observed rate p over `trials` (p may come from an expectation)."""
    z = z_value(confidence)
    denom = 1 + z * z / trials
    centre = (p + z * z / (2 * trials)) / denom
    half = z * math.sqrt(p * (1 - p) / trials + z * z / (4 * trials * trials)) / denom
    return max(0.0, centre - half), min(1.0, centre + half)


def readout(name: str, successes: int, trials: int, threshold: float, confidence: float = 0.9) -> dict:
    low, high = wilson(successes, trials, confidence)
    if low >= threshold:
        verdict = "pass"
    elif high < threshold:
        verdict = "fail"
    else:
        verdict = "inconclusive"
    result = OrderedDict(name=name, successes=successes, trials=trials, rate=round(successes / trials, 4),
                         interval=[round(low, 4), round(high, 4)], confidence=confidence,
                         threshold=threshold, verdict=verdict)
    if verdict == "inconclusive":
        result["trials_needed_at_this_rate"] = plan(successes / trials, threshold, confidence)
    return result


def plan(expected: float, threshold: float, confidence: float = 0.9, max_trials: int = 100000) -> int | None:
    """Smallest n for which the observed rate `expected` gives a decisive verdict against `threshold`."""
    if expected == threshold:
        return None
    for n in range(2, max_trials + 1):
        low, high = wilson_rate(expected, n, confidence)
        if (expected > threshold and low >= threshold) or (expected < threshold and high < threshold):
            return n
    return None


def to_markdown(results: list[dict]) -> str:
    lines = ["| Test | Result | Rate | Interval | Threshold | Verdict |", "|---|---|---|---|---|---|"]
    for r in results:
        lines.append(f"| {r['name']} | {r['successes']} of {r['trials']} | {r['rate']:.1%} | "
                     f"{r['interval'][0]:.1%} to {r['interval'][1]:.1%} ({r['confidence']:.0%}) | "
                     f"{r['threshold']:.1%} | **{r['verdict']}** |")
    notes = [f"- {r['name']}: inconclusive; at this rate you'd need about {r['trials_needed_at_this_rate']} trials in total "
             f"for a clear verdict." for r in results
             if r["verdict"] == "inconclusive" and r.get("trials_needed_at_this_rate")]
    notes += [f"- {r['name']}: inconclusive; the observed rate is at the threshold, so no sample size settles it. "
              f"Revisit the threshold or the test." for r in results
              if r["verdict"] == "inconclusive" and not r.get("trials_needed_at_this_rate")]
    return "\n".join(lines + ([""] + notes if notes else [])) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("readout")
    r.add_argument("--name", default="Test")
    r.add_argument("--successes", type=int)
    r.add_argument("--trials", type=int)
    r.add_argument("--threshold", type=float)
    r.add_argument("--csv", help="CSV with name,successes,trials,threshold")
    r.add_argument("--confidence", type=float, default=0.9)
    r.add_argument("--format", choices=["markdown", "json"], default="markdown")
    p = sub.add_parser("plan")
    p.add_argument("--expected", type=float, required=True)
    p.add_argument("--threshold", type=float, required=True)
    p.add_argument("--confidence", type=float, default=0.9)
    args = parser.parse_args(argv)
    try:
        if args.command == "plan":
            n = plan(args.expected, args.threshold, args.confidence)
            if n is None:
                print("No sample size gives a clear verdict (expected rate equals the threshold, or more than 100,000 trials needed).")
            else:
                print(f"About {n} trials: if the true rate is {args.expected:.1%}, that many trials give a "
                      f"{'pass' if args.expected > args.threshold else 'fail'} against {args.threshold:.1%} "
                      f"at {args.confidence:.0%} confidence.")
            return 0
        if args.csv:
            with open(args.csv, newline="", encoding="utf-8") as fh:
                rows = list(csv.DictReader(fh))
            results = [readout(row["name"], int(row["successes"]), int(row["trials"]), float(row["threshold"]),
                               args.confidence) for row in rows]
        else:
            if None in (args.successes, args.trials, args.threshold):
                parser.error("readout needs --successes, --trials and --threshold, or --csv")
            results = [readout(args.name, args.successes, args.trials, args.threshold, args.confidence)]
    except (OSError, KeyError, ValueError) as exc:
        sys.stderr.write(f"Can't read out the test: {exc}\n")
        return 1
    print(json.dumps(results, indent=2) if args.format == "json" else to_markdown(results), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
