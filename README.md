# To run query parameters
1. /runs
2. /runs?status=failed
3. /runs?pipeline=dealer_sync
4. /runs?status=success&pipeline=pricing_refresh
5. /runs?limit=2
6. /runs?limit=abc

# Modifications to summary endpoint 

@app.get("/runs/summary")
def runs_summary():
    counts = {}
    for run in RUNS:
        counts[run["status"]] = counts.get(run["status"], 0) + 1
    return {"total": len(RUNS), "by_status": counts}


@app.get("/runs/{run_id}")
def get_run(run_id: int):
    for run in RUNS:
        if run["run_id"] == run_id:
            return run
    return {"error": "Run not found"}

# Testing object for post method
{
  "vin": "1HGCM82633A004352",
  "make": "Honda",
  "model": "Accord",
  "year": 2018,
  "price_usd": 18500,
  "zip_code": "02101"
}    

# Creating specific models for Run
class RunCreate(BaseModel):
    pipeline: str
    status: RunStatus
    duration_min: int = Field(ge=0)
    rows_loaded: int = Field(ge=0)


class RunUpdate(BaseModel):
    acknowledged_by: str | None = None
    notes: str | None = None

## RunCreate - used for POST /runs
## RunUpdate - Body of PATCH /runs/{id}
## Run - Responses

```python
def find_run_or_404(run_id: int) -> dict:
    for run in RUNS:
        if run["run_id"] == run_id:
            return run
    raise HTTPException(status_code=404, detail=f"Run {run_id} not found")
```

```python
@app.get("/runs/{run_id}", response_model=Run)
def get_run(run_id: int):
    return find_run_or_404(run_id)
```

```python
@app.post("/runs", response_model=Run, status_code=201)
def create_run(run: RunCreate):
    new_id = max(r["run_id"] for r in RUNS) + 1
    new_run = {"run_id": new_id, **run.model_dump(mode="json")}
    RUNS.append(new_run)
    return new_run
```

# Test
{
  "pipeline": "listings_ingest",
  "status": "failed",
  "duration_min": 5,
  "rows_loaded": 0
}    
# Delete
```python
@app.delete("/runs/{run_id}", status_code=204)
def delete_run(run_id: int):
    run = find_run_or_404(run_id)
    RUNS.remove(run)
 ```   