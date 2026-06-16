<<<<<<< HEAD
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
=======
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
>>>>>>> 6b83e37a6afa868cf2beabfed5e791403453804d
