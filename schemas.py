from pydantic import BaseModel, Field
from datetime import datetime

class WaterInput(BaseModel):
    village: str = "Unknown"
    ph: float = Field(ge=0, le=14)
    hardness: float; solids: float; chloramines: float
    sulfate: float; conductivity: float; organic_carbon: float
    trihalomethanes: float; turbidity: float

class PredictionOut(BaseModel):
    potable: bool
    probability: float

class TestRecord(WaterInput):
    id: int
    potable: bool
    probability: float
    created_at: datetime
    model_config = {"from_attributes": True}