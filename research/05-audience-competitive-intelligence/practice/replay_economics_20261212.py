#!/usr/bin/env python3
"""Estimate annual labor value from historical citation replay.

Inputs are operator-supplied assumptions. This tool does not fetch prices,
measure product performance, or make a vendor recommendation.
"""
from __future__ import annotations

import argparse
import json
from decimal import Decimal, ROUND_HALF_UP


def calculate(cases: int, manual_minutes: Decimal, archived_minutes: Decimal,
              hourly_rate: Decimal, archive_annual_cost: Decimal,
              integration_one_time_cost: Decimal,
              amortization_years: Decimal) -> dict[str, Decimal]:
    if cases < 0:
        raise ValueError("cases must be non-negative")
    if amortization_years <= 0:
        raise ValueError("amortization_years must be positive")
    for name, value in (
        ("manual_minutes", manual_minutes),
        ("archived_minutes", archived_minutes),
        ("hourly_rate", hourly_rate),
        ("archive_annual_cost", archive_annual_cost),
        ("integration_one_time_cost", integration_one_time_cost),
    ):
        if value < 0:
            raise ValueError(f"{name} must be non-negative")
    labor_saved = (Decimal(cases) * (manual_minutes - archived_minutes)
                   / Decimal(60) * hourly_rate)
    annualized_integration = integration_one_time_cost / amortization_years
    annualized_cost = archive_annual_cost + annualized_integration
    return {
        "annual_labor_value_saved": labor_saved,
        "annualized_integration_cost": annualized_integration,
        "annual_archive_cost": archive_annual_cost,
        "annualized_total_cost": annualized_cost,
        "net_annual_value": labor_saved - annualized_cost,
        "break_even_max_annual_archive_cost": labor_saved - annualized_integration,
    }


def money(value: Decimal) -> str:
    return f"{value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):.2f}"


def self_test() -> None:
    result = calculate(1800, Decimal("12"), Decimal("3"), Decimal("48"),
                       Decimal("2400"), Decimal("6000"), Decimal("3"))
    assert result["annual_labor_value_saved"] == Decimal("12960")
    assert result["annualized_total_cost"] == Decimal("4400")
    assert result["net_annual_value"] == Decimal("8560")
    assert result["break_even_max_annual_archive_cost"] == Decimal("10960")
    try:
        calculate(1, Decimal("1"), Decimal("1"), Decimal("1"), Decimal("1"),
                  Decimal("1"), Decimal("0"))
    except ValueError:
        pass
    else:
        raise AssertionError("zero amortization period must be rejected")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=int)
    parser.add_argument("--manual-minutes", type=Decimal)
    parser.add_argument("--archived-minutes", type=Decimal)
    parser.add_argument("--hourly-rate", type=Decimal)
    parser.add_argument("--archive-annual-cost", type=Decimal)
    parser.add_argument("--integration-one-time-cost", type=Decimal)
    parser.add_argument("--amortization-years", type=Decimal)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print("self_test: PASS")
        return 0
    required = (args.cases, args.manual_minutes, args.archived_minutes,
                args.hourly_rate, args.archive_annual_cost,
                args.integration_one_time_cost, args.amortization_years)
    if any(value is None for value in required):
        parser.error("all cost inputs are required unless --self-test is used")
    result = calculate(args.cases, args.manual_minutes, args.archived_minutes,
                       args.hourly_rate, args.archive_annual_cost,
                       args.integration_one_time_cost, args.amortization_years)
    print(json.dumps({key: money(value) for key, value in result.items()}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
