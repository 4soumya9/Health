import heapq
from collections import deque
from typing import Dict, List

from app.models.patient import VitalInput, PatientRiskOutput


# ---------------------------------------------------------------------------
# Data Structures (as required)
# ---------------------------------------------------------------------------

# HashMap  – stores the latest vitals for each patient by ID
patient_state: Dict[str, VitalInput] = {}

# Queue – keeps a bounded history of the most recent vitals submissions
vitals_queue: deque = deque(maxlen=1000)


# ---------------------------------------------------------------------------
# Risk Service
# ---------------------------------------------------------------------------

class RiskService:
    """Threshold-based anomaly detection for ICU patient vitals."""

    # Thresholds
    HR_THRESHOLD = 120    # heart_rate > 120  → High heart rate
    OX_THRESHOLD = 90     # oxygen     < 90   → Low oxygen
    TEMP_THRESHOLD = 101  # temperature > 101 → High temperature

    # Priority map used for the Priority Queue (higher = more urgent)
    PRIORITY_MAP = {"High": 3, "Medium": 2, "Low": 1}

    # ------------------------------------------------------------------
    @staticmethod
    def _evaluate(vital: VitalInput) -> PatientRiskOutput:
        """Evaluate a single patient's vitals and return a risk output."""
        reasons: List[str] = []

        # Check each threshold (skip if value is missing / None)
        if vital.heart_rate is not None and vital.heart_rate > RiskService.HR_THRESHOLD:
            reasons.append("High heart rate")

        if vital.oxygen is not None and vital.oxygen < RiskService.OX_THRESHOLD:
            reasons.append("Low oxygen")

        if vital.temperature is not None and vital.temperature > RiskService.TEMP_THRESHOLD:
            reasons.append("High temperature")

        # Determine risk level
        abnormal_count = len(reasons)
        if abnormal_count >= 2:
            risk = "High"
        elif abnormal_count == 1:
            risk = "Medium"
        else:
            risk = "Low"

        return PatientRiskOutput(
            patient=vital.patient,
            risk=risk,
            score=abnormal_count,
            reasons=reasons,
            heart_rate=vital.heart_rate,
            oxygen=vital.oxygen,
            temperature=vital.temperature,
        )

    # ------------------------------------------------------------------
    @staticmethod
    def process_vitals(vitals: List[VitalInput]) -> List[PatientRiskOutput]:
        """
        Process a batch of vitals:
        1. Store each in the HashMap and Queue.
        2. Evaluate risk for each patient.
        3. Use a Priority Queue (heapq) to return highest-risk patients first.
        """
        # Priority Queue – list of (-priority, insertion_index, output)
        pq: list = []

        for idx, vital in enumerate(vitals):
            # Store in HashMap (latest state) and Queue (history)
            patient_state[vital.patient] = vital
            vitals_queue.append(vital)

            # Evaluate risk
            output = RiskService._evaluate(vital)

            # Push into min-heap with negative priority → max-heap behaviour
            heapq.heappush(pq, (-RiskService.PRIORITY_MAP[output.risk], idx, output))

        # Drain the priority queue into a sorted result list
        results: List[PatientRiskOutput] = []
        while pq:
            _, _, output = heapq.heappop(pq)
            results.append(output)

        return results

    @staticmethod
    def get_patient_state() -> Dict[str, VitalInput]:
        return patient_state

    @staticmethod
    def get_vitals_history() -> List[VitalInput]:
        return list(vitals_queue)

