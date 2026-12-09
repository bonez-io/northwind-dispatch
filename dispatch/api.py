from fastapi import FastAPI, HTTPException

from . import carriers, pricing

app = FastAPI(title="Northwind Dispatch")


@app.get("/quote")
def quote(weight_kg: int, distance_km: int, express: bool = False):
    try:
        cents = pricing.quote_cents(weight_kg, distance_km, express)
        carrier = carriers.choose(weight_kg)
    except (ValueError, LookupError) as err:
        raise HTTPException(400, str(err))
    return {"price_cents": cents, "carrier": carrier.code}
