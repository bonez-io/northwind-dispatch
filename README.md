# Northwind Dispatch

Dispatch API for Northwind Freight: assigns shipments to carriers, quotes prices and tracks delivery windows.

Northwind Freight is a fictional company. This repository is a demo fixture for Bonez.

## Services
- `dispatch/api.py`: the HTTP API (FastAPI)
- `dispatch/pricing.py`: quotes, in integer cents
- `dispatch/carriers.py`: carrier selection
- `dispatch/retries.py`: idempotent retries for carrier webhooks

## Run
    pip install -r requirements.txt
    uvicorn dispatch.api:app --reload
