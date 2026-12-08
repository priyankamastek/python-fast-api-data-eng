from enum import Enum
from pydantic import BaseModel, Field


class RunStatus(str, Enum):
    success = "success"
    failed = "failed"
    late = "late"

# Accept object - one class for validating incoming object
# Send object - one class for outgoing objects

class Run(BaseModel):
    run_id: int
    pipeline: str
    status: RunStatus
   

# Request object schema validation
# Field lets you attach extra rules and metadata to a model field, beyond just its type.
class ListingIn(BaseModel):
    vin: str = Field(pattern=r"^[A-HJ-NPR-Z0-9]{17}$")
    make: str
    model: str
    year: int = Field(ge=1980, le=2027)
    price_usd: float = Field(gt=0)
    zip_code: str = Field(pattern=r"^\d{5}$")    
    