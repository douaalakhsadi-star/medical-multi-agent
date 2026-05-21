from typing_extensions import TypedDict
from typing import List

class MedicalState(TypedDict, total=False):

    messages: List[str]

    next: str

    patient_case: str

    question_count: int

    diagnostic_summary: str

    interim_care: str

    physician_treatment: str

    final_report: str