from fastapi import APIRouter, HTTPException
from typing import List

from app.models.patient import VitalInput, PatientRiskOutput
from app.services.risk_service import RiskService

router = APIRouter()


@router.post("/", response_model=List[PatientRiskOutput])
async def submit_vitals(vitals: List[VitalInput]):
    """
    Accept a list of patient vitals, evaluate risk, and return
    results sorted by highest risk first.
    """
    # Edge case: empty list
    if not vitals:
        raise HTTPException(status_code=400, detail="Patient vitals list cannot be empty")

    return RiskService.process_vitals(vitals)


@router.get("/state")
async def get_state():
    """Get the current latest vitals for all patients (HashMap)."""
    return RiskService.get_patient_state()


@router.get("/history", response_model=List[VitalInput])
async def get_history():
    """Get the recent vitals submissions (Queue)."""
    return RiskService.get_vitals_history()

