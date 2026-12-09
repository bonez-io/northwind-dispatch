"""Quotes for a shipment. All money is integer cents: never floats (see docs/decisions.md, D-003)."""

BASE_FEE_CENTS = 1_500
PER_KG_CENTS = 85
FUEL_SURCHARGE_BPS = 1_200  # 12.00%, in basis points


def quote_cents(weight_kg: int, distance_km: int, express: bool = False) -> int:
    """Price of a shipment in cents."""
    if weight_kg <= 0 or distance_km <= 0:
        raise ValueError("weight and distance must be positive")
    subtotal = BASE_FEE_CENTS + weight_kg * PER_KG_CENTS + distance_km * 4
    if express:
        subtotal *= 2
    surcharge = subtotal * FUEL_SURCHARGE_BPS // 10_000
    return subtotal + surcharge
