#!/usr/bin/env python3
"""Plan and read out A/B tests on rates (conversion, no-show, click-through, churn).

Commands
  plan     Sample size per arm for a two-sided test of two proportions.
             plan --baseline 0.056 --mde 0.01 [--relative] [--alpha 0.05] [--power 0.8] [--daily-units 1000]
  readout  Check and analyze results from a JSON file:
             {"design": {"split": {"control": 0.5, "variant": 0.5}, "alpha": 0.05, "planned_units_per_arm": 10000},
              "results": {"control": {"visits": 10512, "no_shows": 588, ...}, "variant": {...}}}
             readout exp.json --units visits --metric no_shows --lower-is-better \\
                     --guardrail "unsubscribes<=0.005" [--min-effect 0.005] [--control control --variant variant]
           --min-effect is the smallest improvement that matters, from the decision rule (absolute,
           in the metric's units). With it, a significant result counts as a win only if the
           whole confidence interval reaches it.

The readout reports, in this order:
  1. Sample ratio mismatch (SRM): a chi-square test of the observed split against the
     planned one. If p < 0.001 the assignment is broken and the result is INVALID, whatever
     the metric says.
  2. The primary metric: rates, absolute and relative difference, a confidence interval for
     the difference, and a two-sided p-value (pooled z-test).
  3. Guardrails: each metric's rate per unit in the variant against its limit.
  4. A verdict: invalid (SRM), win, loss, inconclusive (not significant), win with a
     guardrail breach, or, with --min-effect, significant but too small (the whole interval
     falls short of the minimum) or significant but unclear (the interval spans it). It never
     says "ship"; the decision rule and the team decide.

Standard library only; deterministic.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import OrderedDict
from statistics import NormalDist

ND = NormalDist()
GUARD_RE = re.compile(r"^(\w+)\s*(<=|>=)\s*([0-9.]+)$")


def sample_size(baseline: float, mde: float, alpha: float = 0.05, power: float = 0.8, relative: bool = False) -> int:
    p1 = baseline
    delta = baseline * mde if relative else mde
    p2 = p1 + delta if p1 + delta <= 1 else p1 - delta
    if not (0 < p1 < 1 and 0 < p2 < 1) or delta == 0:
        raise ValueError("baseline and baseline ± MDE must be between 0 and 1, and MDE non-zero")
    z_a, z_b = ND.inv_cdf(1 - alpha / 2), ND.inv_cdf(power)
    p_bar = (p1 + p2) / 2
    n = (z_a * math.sqrt(2 * p_bar * (1 - p_bar)) + z_b * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p2 - p1) ** 2
    return math.ceil(n)


def srm(observed: dict[str, float], split: dict[str, float]) -> tuple[float, float]:
    total = sum(observed.values())
    weights = sum(split.get(k, 0) for k in observed)
    chi = sum((observed[k] - total * split[k] / weights) ** 2 / (total * split[k] / weights) for k in observed)
    dof = len(observed) - 1
    if dof != 1:
        raise ValueError("SRM check supports two arms")
    p = math.erfc(math.sqrt(chi / 2))
    return chi, p


def two_proportions(x1, n1, x2, n2, alpha=0.05) -> OrderedDict:
    p1, p2 = x1 / n1, x2 / n2
    pooled = (x1 + x2) / (n1 + n2)
    se_pooled = math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
    z = (p2 - p1) / se_pooled if se_pooled else 0.0
    p_value = 2 * (1 - ND.cdf(abs(z)))
    se = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    z_ci = ND.inv_cdf(1 - alpha / 2)
    diff = p2 - p1
    return OrderedDict(control_rate=round(p1, 6), variant_rate=round(p2, 6), difference=round(diff, 6),
                       relative_change=None if p1 == 0 else round(diff / p1, 4),
                       ci_low=round(diff - z_ci * se, 6), ci_high=round(diff + z_ci * se, 6),
                       z=round(z, 3), p_value=round(p_value, 5), significant=p_value < alpha)


def readout(data: dict, units: str, metric: str, lower_is_better=False, guardrails=(), control="control", variant="variant",
            min_effect: float | None = None) -> dict:
    design = data.get("design", {})
    res = data["results"]
    alpha = float(design.get("alpha", 0.05))
    n1, n2 = float(res[control][units]), float(res[variant][units])
    out = OrderedDict(units=units, metric=metric, alpha=alpha, n_control=int(n1), n_variant=int(n2))
    split = design.get("split") or {control: 0.5, variant: 0.5}
    chi, p_srm = srm({control: n1, variant: n2}, split)
    out["srm"] = OrderedDict(planned_split=split, chi_square=round(chi, 3), p_value=round(p_srm, 6), mismatch=p_srm < 0.001)
    planned = design.get("planned_units_per_arm")
    if planned:
        out["reached_planned_sample"] = min(n1, n2) >= float(planned)
    out["primary"] = two_proportions(float(res[control][metric]), n1, float(res[variant][metric]), n2, alpha)
    out["guardrails"] = []
    breach = False
    for spec in guardrails:
        m = GUARD_RE.match(spec.replace(" ", ""))
        if not m:
            raise ValueError(f"guardrail '{spec}' must look like name<=0.005 or name>=0.9 (rate per unit)")
        name, op, limit = m.group(1), m.group(2), float(m.group(3))
        rate_c = float(res[control][name]) / n1
        rate_v = float(res[variant][name]) / n2
        ok = rate_v <= limit if op == "<=" else rate_v >= limit
        breach = breach or not ok
        out["guardrails"].append(OrderedDict(metric=name, limit=f"{op} {limit}", control_rate=round(rate_c, 6),
                                             variant_rate=round(rate_v, 6), within_limit=ok))
    p = out["primary"]
    better = (p["difference"] < 0) if lower_is_better else (p["difference"] > 0)
    if out["srm"]["mismatch"]:
        verdict = "invalid: sample ratio mismatch, so the assignment or logging is broken; don't use this result"
    elif not p["significant"]:
        verdict = "inconclusive: no significant difference on the primary metric"
    elif better and min_effect is not None and (
            (-p["ci_low"] if lower_is_better else p["ci_high"]) < min_effect):
        verdict = (f"significant but too small: the whole confidence interval falls short of the minimum effect "
                   f"that matters ({min_effect:g}), so this isn't a win under the decision rule")
    elif better and min_effect is not None and (
            (-p["ci_high"] if lower_is_better else p["ci_low"]) < min_effect):
        verdict = (f"significant but unclear: the confidence interval spans the minimum effect that matters "
                   f"({min_effect:g}); the result may or may not meet the decision rule")
    elif better and breach:
        verdict = "win on the primary metric, but a guardrail is breached"
    elif better:
        verdict = "win on the primary metric, guardrails within limits"
    else:
        verdict = "loss: the variant is significantly worse on the primary metric"
    out["verdict"] = verdict
    return out


def to_markdown(r: dict) -> str:
    p = r["primary"]
    lines = ["# A/B test readout", "",
             f"**Verdict:** {r['verdict']}", "",
             "## 1. Sample ratio check", "",
             f"Control {r['n_control']:,} vs variant {r['n_variant']:,} {r['units']} (planned split {r['srm']['planned_split']}): "
             f"chi-square {r['srm']['chi_square']}, p = {r['srm']['p_value']:.6f}"
             + (" → **mismatch**." if r["srm"]["mismatch"] else " → OK."), ""]
    if "reached_planned_sample" in r:
        lines += [f"Planned sample per arm reached: {'yes' if r['reached_planned_sample'] else 'no'}.", ""]
    lines += ["## 2. Primary metric: " + r["metric"], "",
              "| Control rate | Variant rate | Difference | Relative change | CI for difference | p-value |",
              "|---|---|---|---|---|---|",
              f"| {p['control_rate']:.2%} | {p['variant_rate']:.2%} | {p['difference']:+.2%} | "
              f"{'' if p['relative_change'] is None else format(p['relative_change'], '+.1%')} | "
              f"{p['ci_low']:+.2%} to {p['ci_high']:+.2%} ({1 - r['alpha']:.0%}) | {p['p_value']:.4f} |", ""]
    if r["guardrails"]:
        lines += ["## 3. Guardrails", "", "| Metric | Limit (rate per unit) | Control | Variant | Within limit |", "|---|---|---|---|---|"]
        for g in r["guardrails"]:
            lines.append(f"| {g['metric']} | {g['limit']} | {g['control_rate']:.3%} | {g['variant_rate']:.3%} | "
                         f"{'yes' if g['within_limit'] else '**no**'} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    pl = sub.add_parser("plan")
    pl.add_argument("--baseline", type=float, required=True)
    pl.add_argument("--mde", type=float, required=True, help="minimum detectable effect (absolute unless --relative)")
    pl.add_argument("--relative", action="store_true")
    pl.add_argument("--alpha", type=float, default=0.05)
    pl.add_argument("--power", type=float, default=0.8)
    pl.add_argument("--daily-units", type=float, help="units per day across both arms, to estimate duration")
    ro = sub.add_parser("readout")
    ro.add_argument("path")
    ro.add_argument("--units", required=True, help="key of the denominator in results, e.g. visits")
    ro.add_argument("--metric", required=True, help="key of the primary metric count, e.g. no_shows")
    ro.add_argument("--lower-is-better", action="store_true")
    ro.add_argument("--guardrail", action="append", default=[])
    ro.add_argument("--min-effect", type=float, help="smallest improvement that matters (absolute), from the decision rule")
    ro.add_argument("--control", default="control")
    ro.add_argument("--variant", default="variant")
    ro.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        if args.command == "plan":
            n = sample_size(args.baseline, args.mde, args.alpha, args.power, args.relative)
            msg = (f"{n:,} units per arm ({2 * n:,} in total) to detect a change of "
                   f"{args.mde:.1%}{' relative' if args.relative else ' absolute'} from {args.baseline:.2%}, "
                   f"alpha {args.alpha}, power {args.power:.0%}.")
            if args.daily_units:
                msg += f" At {args.daily_units:,.0f} units a day: about {math.ceil(2 * n / args.daily_units)} days (run whole weeks)."
            print(msg)
            return 0
        with open(args.path, encoding="utf-8") as fh:
            data = json.load(fh)
        r = readout(data, args.units, args.metric, args.lower_is_better, args.guardrail, args.control, args.variant,
                    args.min_effect)
        if args.min_effect is not None:
            r["min_effect"] = args.min_effect
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        sys.stderr.write(f"Can't run: {exc}\n")
        return 1
    print(json.dumps(r, indent=2) if args.format == "json" else to_markdown(r), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
