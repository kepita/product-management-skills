#!/usr/bin/env python3
"""Summarize public-API usage by version and endpoint, and check it against SLO targets.

Input: a CSV with columns endpoint, version, calls_30d, clients, error_rate_pct, p95_ms
(p95 may be empty, for example for webhooks).

  python scripts/api_usage.py usage.csv [--error-slo 1.0] [--p95-slo 1000] [--format json]

Reports, per version: share of calls, the largest number of clients on any endpoint (a lower
bound for the clients on that version), and the call-weighted error rate. Per endpoint: whether
it meets the error and latency targets. And v1 endpoints that have a v2 equivalent (same
resource), as deprecation candidates, with the clients still calling them. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path


def num(v):
    t = str(v or "").strip()
    return float(t) if t else None


def resource(endpoint: str) -> str:
    m = re.match(r"^(GET|POST|PUT|PATCH|DELETE)\s+/v\d+/([a-z_]+)", endpoint.strip(), re.I)
    return m.group(2).lower() if m else endpoint.strip().lower()


def analyze(rows, error_slo=1.0, p95_slo=1000) -> OrderedDict:
    total = sum(num(r["calls_30d"]) or 0 for r in rows)
    ver = defaultdict(lambda: [0.0, 0, 0.0])
    eps = []
    for r in rows:
        calls, clients, err, p95 = num(r["calls_30d"]) or 0, int(num(r["clients"]) or 0), num(r["error_rate_pct"]), num(r.get("p95_ms"))
        v = ver[r["version"]]
        v[0] += calls
        v[1] = max(v[1], clients)
        v[2] += calls * (err or 0)
        breaches = []
        if err is not None and err > error_slo:
            breaches.append(f"errors {err:g}% > {error_slo:g}%")
        if p95 is not None and p95 > p95_slo:
            breaches.append(f"p95 {p95:g} ms > {p95_slo:g} ms")
        eps.append(OrderedDict(endpoint=r["endpoint"], version=r["version"], calls=calls, clients=clients, error_rate_pct=err, p95_ms=p95,
                               meets_slo=not breaches, breaches=breaches, note=(r.get("note") or "").strip()))
    v2_resources = {resource(e["endpoint"]) for e in eps if e["version"] != "v1"}
    candidates = [OrderedDict(endpoint=e["endpoint"], clients=e["clients"], calls=e["calls"], v2_equivalent=resource(e["endpoint"]) in v2_resources)
                  for e in eps if e["version"] == "v1"]
    return OrderedDict(total_calls=total, error_slo_pct=error_slo, p95_slo_ms=p95_slo,
                       versions=OrderedDict((k, OrderedDict(calls=v[0], share=round(v[0] / total, 4) if total else None,
                                                            max_clients_on_an_endpoint=v[1], weighted_error_pct=round(v[2] / v[0], 3) if v[0] else None))
                                            for k, v in sorted(ver.items())),
                       endpoints=eps, breaching=[e["endpoint"] for e in eps if not e["meets_slo"]], v1_deprecation_candidates=candidates)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--error-slo", type=float, default=1.0)
    parser.add_argument("--p95-slo", type=float, default=1000)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        with open(args.path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
        need = {"endpoint", "version", "calls_30d", "clients", "error_rate_pct"}
        if not rows or not need <= set(rows[0]):
            raise ValueError("the CSV needs columns " + ", ".join(sorted(need)))
        res = analyze(rows, args.error_slo, args.p95_slo)
    except (OSError, ValueError) as exc:
        sys.stderr.write(f"Can't analyze: {exc}\n")
        return 1
    if args.format == "json":
        print(json.dumps(res, indent=2))
        return 0
    lines = ["# API usage", "", f"{res['total_calls']:,.0f} calls in 30 days. SLO targets: errors ≤ {res['error_slo_pct']:g}%, p95 ≤ {res['p95_slo_ms']:g} ms.", "",
             "| Version | Share of calls | Clients (at least) | Weighted error rate |", "|---|---|---|---|"]
    lines += [f"| {k} | {v['share']:.0%} | {v['max_clients_on_an_endpoint']} | {v['weighted_error_pct']}% |" for k, v in res["versions"].items()]
    lines += ["", "| Endpoint | Version | Calls | Clients | Errors | p95 | Meets SLO | Note |", "|---|---|---|---|---|---|---|---|"]
    for e in res["endpoints"]:
        lines.append(f"| {e['endpoint']} | {e['version']} | {e['calls']:,.0f} | {e['clients']} | {e['error_rate_pct']}% | {e['p95_ms'] or ''} | "
                     f"{'yes' if e['meets_slo'] else '**no**: ' + '; '.join(e['breaches'])} | {e['note']} |")
    if res["v1_deprecation_candidates"]:
        lines += ["", "**v1 deprecation candidates:** " + "; ".join(f"{c['endpoint']} ({c['clients']} clients" + (", v2 equivalent exists)" if c["v2_equivalent"] else ", no v2 equivalent)") for c in res["v1_deprecation_candidates"])]
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
