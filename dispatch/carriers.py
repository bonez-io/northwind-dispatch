"""Carrier selection. A carrier marked paused is never chosen, even if it is the cheapest."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Carrier:
    code: str
    max_weight_kg: int
    rate_bps: int
    paused: bool = False


CARRIERS = [
    Carrier("AXL", max_weight_kg=500, rate_bps=10_000),
    Carrier("BRV", max_weight_kg=2_000, rate_bps=9_400),
    Carrier("CMT", max_weight_kg=20_000, rate_bps=11_000, paused=True),
]


def choose(weight_kg: int) -> Carrier:
    options = [c for c in CARRIERS if not c.paused and c.max_weight_kg >= weight_kg]
    if not options:
        raise LookupError(f"no active carrier takes {weight_kg} kg")
    return min(options, key=lambda c: c.rate_bps)
