#!/usr/bin/env python3
"""Business-case model: NPV, IRR, ROI, payback, scenarios and sensitivity.

Input is a JSON file of cost and benefit lines per period; output is Markdown (default)
or JSON. Standard library only; deterministic.

  python scripts/npv_model.py model.json
  python scripts/npv_model.py model.json --format json
  python scripts/npv_model.py model.json --sensitivity 0.5

Input format (see assets/model-input-example.json):
{
  "name": "Reschedule suggestions",
  "currency": "EUR",
  "period": "month",                 # month | quarter | year
  "periods": 36,                     # horizon, in periods
  "discount_rate_annual": 0.12,      # e.g. the company's hurdle rate
  "items": [
    {"name": "Build: 3 engineers", "type": "cost", "amount": 31500, "start": 1, "end": 4},
    {"name": "Cloud run cost", "type": "cost", "amount": 1800, "start": 5},
    {"name": "Retained ARR", "type": "benefit", "amount": 9000, "start": 5, "ramp_periods": 6,
     "source": "finance assumptions; exit survey", "confidence": "low"}
  ],
  "scenarios": {"pessimistic": {"benefit": 0.5, "cost": 1.25}, "optimistic": {"benefit": 1.3, "cost": 0.9}}
}

Item fields: name, type (cost | benefit), amount (per period), start (first period, 1-based,
default 1), end (last period, default the horizon), ramp_periods (linear ramp-up from the start,
default 0), source and confidence (echoed in the output; every amount should have a source).

Conventions: cash flows fall at the end of each period and are discounted with the periodic
rate equivalent to the annual rate. A "base" scenario (multipliers 1.0) is always included.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import OrderedDict

PERIODS_PER_YEAR = {"month": 12, "quarter": 4, "year": 1}
DEFAULT_SCENARIOS = OrderedDict([
    ("pessimistic", {"benefit": 0.5, "cost": 1.25}),
    ("base", {"benefit": 1.0, "cost": 1.0}),
    ("optimistic", {"benefit": 1.3, "cost": 0.9}),
])


class ModelError(ValueError):
    pass


def load_model(data: dict) -> dict:
    period = data.get("period", "month")
    if period not in PERIODS_PER_YEAR:
        raise ModelError(f"period must be one of {', '.join(PERIODS_PER_YEAR)}")
    periods = int(data.get("periods", 0))
    if periods <= 0:
        raise ModelError("periods must be a positive number")
    rate = float(data.get("discount_rate_annual", 0.1))
    items = []
    for raw in data.get("items", []):
        kind = raw.get("type")
        if kind not in ("cost", "benefit"):
            raise ModelError(f"item '{raw.get('name')}' needs type cost or benefit")
        start = int(raw.get("start", 1))
        end = int(raw.get("end", periods))
        if start < 1 or end < start:
            raise ModelError(f"item '{raw.get('name')}' has an invalid start/end")
        items.append({
            "name": raw.get("name", "unnamed"), "type": kind, "amount": float(raw["amount"]),
            "start": start, "end": min(end, periods), "ramp": int(raw.get("ramp_periods", 0)),
            "source": raw.get("source", ""), "confidence": raw.get("confidence", ""),
        })
    if not items:
        raise ModelError("the model has no items")
    scenarios = OrderedDict()
    given = data.get("scenarios") or {k: v for k, v in DEFAULT_SCENARIOS.items() if k != "base"}
    for name, mult in given.items():
        scenarios[name] = {"benefit": float(mult.get("benefit", 1.0)), "cost": float(mult.get("cost", 1.0))}
    scenarios.setdefault("base", {"benefit": 1.0, "cost": 1.0})
    order = [n for n in ("pessimistic", "base", "optimistic") if n in scenarios] + \
            [n for n in scenarios if n not in ("pessimistic", "base", "optimistic")]
    return {"name": data.get("name", "Business case"), "currency": data.get("currency", "EUR"),
            "period": period, "periods": periods, "rate": rate, "items": items,
            "scenarios": OrderedDict((n, scenarios[n]) for n in order)}


def item_flows(item: dict, periods: int) -> list[float]:
    flows = [0.0] * periods
    for t in range(item["start"], item["end"] + 1):
        factor = 1.0
        if item["ramp"] > 0:
            factor = min(1.0, (t - item["start"] + 1) / item["ramp"])
        flows[t - 1] = item["amount"] * factor
    return flows


def net_flows(model: dict, benefit_mult=1.0, cost_mult=1.0, override=None) -> list[float]:
    """Net cash flow per period. `override` = (item index, multiplier) for sensitivity."""
    net = [0.0] * model["periods"]
    for i, item in enumerate(model["items"]):
        mult = benefit_mult if item["type"] == "benefit" else cost_mult
        if override and override[0] == i:
            mult *= override[1]
        sign = 1 if item["type"] == "benefit" else -1
        for t, value in enumerate(item_flows(item, model["periods"])):
            net[t] += sign * mult * value
    return net


def periodic_rate(annual: float, period: str) -> float:
    return (1 + annual) ** (1 / PERIODS_PER_YEAR[period]) - 1


def npv(flows: list[float], rate: float) -> float:
    return sum(f / (1 + rate) ** (t + 1) for t, f in enumerate(flows))


def irr(flows: list[float]) -> float | None:
    """Periodic IRR by bisection; None when there's no sign change."""
    lo, hi = -0.99, 10.0
    f_lo, f_hi = npv(flows, lo), npv(flows, hi)
    if math.isnan(f_lo) or f_lo * f_hi > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        f_mid = npv(flows, mid)
        if abs(f_mid) < 1e-9:
            return mid
        if f_lo * f_mid < 0:
            hi, f_hi = mid, f_mid
        else:
            lo, f_lo = mid, f_mid
    return (lo + hi) / 2


def payback(flows: list[float], rate: float | None = None) -> int | None:
    total = 0.0
    for t, f in enumerate(flows):
        total += f if rate is None else f / (1 + rate) ** (t + 1)
        if total >= 0 and any(x < 0 for x in flows[: t + 1]):
            return t + 1
    return None


def evaluate(model: dict, sensitivity: float = 0.3) -> dict:
    rate_p = periodic_rate(model["rate"], model["period"])
    ppy = PERIODS_PER_YEAR[model["period"]]
    result = OrderedDict(name=model["name"], currency=model["currency"], period=model["period"],
                         periods=model["periods"], discount_rate_annual=model["rate"], scenarios=OrderedDict())
    for name, mult in model["scenarios"].items():
        flows = net_flows(model, mult["benefit"], mult["cost"])
        costs = sum(mult["cost"] * sum(item_flows(i, model["periods"])) for i in model["items"] if i["type"] == "cost")
        benefits = sum(mult["benefit"] * sum(item_flows(i, model["periods"])) for i in model["items"] if i["type"] == "benefit")
        r = irr(flows)
        result["scenarios"][name] = OrderedDict(
            benefit_multiplier=mult["benefit"], cost_multiplier=mult["cost"],
            total_cost=round(costs, 2), total_benefit=round(benefits, 2),
            npv=round(npv(flows, rate_p), 2),
            irr_annual=None if r is None else round((1 + r) ** ppy - 1, 4),
            roi=None if costs == 0 else round((benefits - costs) / costs, 4),
            payback_period=payback(flows), discounted_payback_period=payback(flows, rate_p),
            yearly_net=[round(sum(flows[y * ppy:(y + 1) * ppy]), 2) for y in range(math.ceil(model["periods"] / ppy))],
        )
    base_npv = npv(net_flows(model), rate_p)
    tornado = []
    for i, item in enumerate(model["items"]):
        low = npv(net_flows(model, override=(i, 1 - sensitivity)), rate_p) - base_npv
        high = npv(net_flows(model, override=(i, 1 + sensitivity)), rate_p) - base_npv
        tornado.append(OrderedDict(item=item["name"], type=item["type"], npv_if_lower=round(low, 2),
                                   npv_if_higher=round(high, 2), swing=round(abs(high - low), 2),
                                   source=item["source"], confidence=item["confidence"]))
    tornado.sort(key=lambda x: -x["swing"])
    result["sensitivity"] = OrderedDict(change=sensitivity, items=tornado)
    # Break-even: the benefit multiplier at which base NPV is zero.
    benefit_npv = npv(net_flows(model, 1.0, 0.0), rate_p)
    cost_npv = -npv(net_flows(model, 0.0, 1.0), rate_p)
    result["break_even_benefit_multiplier"] = None if benefit_npv == 0 else round(cost_npv / benefit_npv, 3)
    result["unsourced_items"] = [i["name"] for i in model["items"] if not i["source"]]
    return result


def money(value: float, currency: str) -> str:
    sign = "-" if value < 0 else ""
    return f"{sign}{currency} {abs(value):,.0f}"


def to_markdown(res: dict) -> str:
    c = res["currency"]
    unit = res["period"]
    lines = [f"# Model: {res['name']}", "",
             f"Horizon {res['periods']} {unit}s · discount rate {res['discount_rate_annual']:.1%} a year · "
             f"cash flows at the end of each {unit}.", "",
             "| Scenario | Benefit × | Cost × | Total cost | Total benefit | NPV | IRR (annual) | ROI | Payback | Discounted payback |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for name, s in res["scenarios"].items():
        irr_txt = "n/a" if s["irr_annual"] is None else f"{s['irr_annual']:.0%}"
        roi_txt = "n/a" if s["roi"] is None else f"{s['roi']:.0%}"
        pb = "not within horizon" if s["payback_period"] is None else f"{unit} {s['payback_period']}"
        dpb = "not within horizon" if s["discounted_payback_period"] is None else f"{unit} {s['discounted_payback_period']}"
        lines.append(f"| {name} | {s['benefit_multiplier']} | {s['cost_multiplier']} | {money(s['total_cost'], c)} | "
                     f"{money(s['total_benefit'], c)} | {money(s['npv'], c)} | {irr_txt} | {roi_txt} | {pb} | {dpb} |")
    base = res["scenarios"].get("base")
    if base:
        lines += ["", "Net cash flow per year (base): " + ", ".join(
            f"year {i + 1}: {money(v, c)}" for i, v in enumerate(base["yearly_net"]))]
    be = res["break_even_benefit_multiplier"]
    if be is not None:
        lines.append(f"Break-even: benefits can fall to {be:.0%} of the base estimate before NPV turns negative.")
    lines += ["", f"## Sensitivity (each line ±{res['sensitivity']['change']:.0%}, base NPV change)", "",
              "| Line | Type | If lower | If higher | Confidence | Source |", "|---|---|---|---|---|---|"]
    for t in res["sensitivity"]["items"]:
        lines.append(f"| {t['item']} | {t['type']} | {money(t['npv_if_lower'], c)} | {money(t['npv_if_higher'], c)} | "
                     f"{t['confidence'] or '?'} | {t['source'] or '**no source**'} |")
    if res["unsourced_items"]:
        lines += ["", "**Lines without a source:** " + ", ".join(res["unsourced_items"])]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("model", help="model JSON file")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--sensitivity", type=float, default=0.3, help="change per line for the tornado (default 0.3)")
    args = parser.parse_args(argv)
    try:
        with open(args.model, encoding="utf-8") as fh:
            model = load_model(json.load(fh))
    except (OSError, json.JSONDecodeError, KeyError, ModelError, ValueError) as exc:
        sys.stderr.write(f"Can't read the model: {exc}\n")
        return 1
    res = evaluate(model, args.sensitivity)
    print(json.dumps(res, indent=2) if args.format == "json" else to_markdown(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
