from typing import TypedDict, Literal, List

class MedicalState(TypedDict, total=False):
    patient_case: str

    questions: List[str]
    answers: List[str]
    question_count: int

    diagnostic_summary: str
    interim_care: str

    physician_treatment: str
    final_report: str

    next: Literal[
        "diagnostic_agent",
        "physician_review",
        "report_agent",
        "FINISH"
    ]