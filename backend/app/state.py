from typing import TypedDict, List, Literal


class MedicalState(TypedDict, total=False):

    # input patient
    patient_case: str

    # conversation / raisonnement IA
    messages: List[str]

    # questions (si ton graph en pose)
    questions: List[str]
    answers: List[str]

    question_count: int

    # résultats IA
    diagnostic_summary: str
    interim_care: str

    # validation médecin
    physician_treatment: str

    # sortie finale
    final_report: str

    # contrôle du flow LangGraph
    next: Literal[
        "diagnostic_agent",
        "physician_review",
        "report_agent",
        "FINISH"
    ]