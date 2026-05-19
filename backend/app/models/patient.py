from pydantic import BaseModel, Field, field_validator
from typing import List, Optional


class VitalInput(BaseModel):
    """Pydantic model for incoming patient vitals data."""
    patient: str
    heart_rate: Optional[float] = Field(None, ge=0, description="Heart rate in bpm")
    oxygen: Optional[float] = Field(None, ge=0, description="Blood oxygen saturation %")
    temperature: Optional[float] = Field(None, ge=0, description="Body temperature in °F")

    @field_validator("patient")
    @classmethod
    def patient_not_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Patient ID cannot be empty")
        return v.strip()


class PatientRiskOutput(BaseModel):
    """Pydantic model for the risk assessment result."""
    patient: str
    risk: str
    score: int  # number of abnormal conditions (0-3)
    reasons: List[str]
    heart_rate: Optional[float] = None
    oxygen: Optional[float] = None
    temperature: Optional[float] = None
