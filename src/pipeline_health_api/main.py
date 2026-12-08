"""
 To start the new project from cmd, follow these steps
uv init pipeline-health-api
cd pipeline-health-api
uv add fastapi "uvicorn[standard]"
uv run python -c "import fastapi, uvicorn; print(fastapi.__version__, uvicorn.__version__)"

To run the code from cmd: uv run uvicorn pipeline_health_api.main:app --reload
"""
from fastapi import FastAPI, HTTPException
from pipeline_health_api.models import Run, RunStatus, ListingIn

# create the object of FastAPI
app = FastAPI(title = "Pipeline API")

# / - refer to application locally - localhost
# http://localhost:5000 - base URL
@app.get("/")
def root():
    return {"message": "Pipeline API is running"}

# http://localhost:5000/health/
@app.get("/health")
def health_check():
    return {"health": "OK"}

# passing paramters, Pydantics - validations, Connect to database

RUNS = [
    {"run_id": 101, "pipeline": "listings_ingest", "status": "success", "duration_min": 14, "rows_loaded": 182340},
    {"run_id": 102, "pipeline": "pricing_refresh", "status": "failed", "duration_min": 3, "rows_loaded": 0},
    {"run_id": 103, "pipeline": "listings_ingest", "status": "late", "duration_min": 47, "rows_loaded": 176912},
    {"run_id": 104, "pipeline": "dealer_sync", "status": "success", "duration_min": 9, "rows_loaded": 41007},
    {"run_id": 105, "pipeline": "pricing_refresh", "status": "success", "duration_min": 11, "rows_loaded": 95120},
    {"run_id": 106, "pipeline": "dealer_sync", "status": "failed", "duration_min": 2, "rows_loaded": 0},
]

# Passing Query parameters (filtering)
# Any function argument that is not in the path becomes a query parameter.
# None makes it optional. limit: int = 10 has a default.

"""@app.get("/runs")
def list_runs(response_model=list[Run]):
    return RUNS
"""
# Passing path parameters: {run_id} is a placeholder in the URL
# /runs/summary
"""@app.get("/runs/{run_id}")
def get_run(run_id: int):
    for run in RUNS:
        if run["run_id"] == run_id:
            return run
    return {"error": "Run not found"}
"""

# DO IT YOURSELF
"""
@app.get("/runs")
def list_runs(status: str | None = None, 
              pipeline: str | None = None, limit: int = 10):

Add one more numeric filter for min_duration 
Test it: /runs?min_duration=10
"""



@app.post("/validate/listing")
def validate_listing(listing: ListingIn):
    return {"valid": True, "vin": listing.vin}


# Pydantics model
@app.get("/runs", response_model=list[Run])
def list_runs(
    status: RunStatus | None = None,
    pipeline: str | None = None,
    limit: int = 10,
):
    results = RUNS

    if status:
        results = [r for r in results if r["status"] == status.value]
    if pipeline:
        results = [r for r in results if r["pipeline"] == pipeline]
    
    return results[:limit]

# Exception handling
@app.get("/runs/{run_id}", response_model=Run)
def get_run(run_id: int):
    for run in RUNS:
        if run["run_id"] == run_id:
            return run
    raise HTTPException(status_code=404, detail=f"Run {run_id} not found")

