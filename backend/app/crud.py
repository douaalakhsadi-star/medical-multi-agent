from backend.app.database import SessionLocal
from backend.app.models import Consultation


def save_consultation(
    patient_case,
    diagnostic_summary,
    interim_care,
    physician_treatment,
    final_report
):

    db = SessionLocal()

    consultation = Consultation(
        patient_case=patient_case,
        diagnostic_summary=diagnostic_summary,
        interim_care=interim_care,
        physician_treatment=physician_treatment,
        final_report=final_report
    )

    db.add(consultation)
    db.commit()
    db.refresh(consultation)

    db.close()

    return consultation