import sqlite3

from agents import (
    diagnostic_agent,
    treatment_agent,
    report_agent
)


def main():

    # -----------------------------------
    # CAS PATIENT TEST
    # -----------------------------------
    patient_case = """
    Patient de 35 ans.

    Fièvre depuis 3 jours.
    Toux sèche.
    Fatigue importante.
    Maux de tête.
    """

    print("\n==============================")
    print("SYSTÈME MULTI-AGENTS MÉDICAL")
    print("==============================")

    # -----------------------------------
    # AGENTS IA
    # -----------------------------------
    diagnosis = diagnostic_agent(patient_case)
    treatment = treatment_agent(patient_case)
    report = report_agent(patient_case)

    interim_care = treatment

    # -----------------------------------
    # AFFICHAGE
    # -----------------------------------
    print("\nDIAGNOSTIC:\n", diagnosis)

    print("\nTRAITEMENT:\n", treatment)

    print("\nRAPPORT FINAL:\n", report)

    # -----------------------------------
    # SAUVEGARDE SQLITE
    # -----------------------------------
    conn = sqlite3.connect("medical.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO consultations (
            patient_case,
            diagnostic_summary,
            interim_care,
            physician_treatment,
            final_report
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        patient_case,
        diagnosis,
        interim_care,
        treatment,
        report
    ))

    conn.commit()
    conn.close()

    print("\n✅ Consultation enregistrée avec succès.")


if __name__ == "__main__":
    main()