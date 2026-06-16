<<<<<<< HEAD
import sqlite3

from agents import (
    diagnostic_agent,
    treatment_agent,
    report_agent
)

# Cas patient
patient_case = """
Patient de 35 ans.

Fièvre depuis 3 jours.
Toux sèche.
Fatigue importante.
Maux de tête.
"""

# Appel des agents
diagnosis = diagnostic_agent(patient_case)

treatment = treatment_agent(patient_case)

# Pour garder la compatibilité avec ta base actuelle
interim_care = treatment

report = report_agent(patient_case)

# Affichage terminal
print("\n==============================")
print("DIAGNOSTIC")
print("==============================")
print(diagnosis)

print("\n==============================")
print("TRAITEMENT")
print("==============================")
print(treatment)

print("\n==============================")
print("RAPPORT FINAL")
print("==============================")
print(report)

# Connexion SQLite
conn = sqlite3.connect("medical.db")
cursor = conn.cursor()

# Insertion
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
=======
def main():
    print("Hello from medical-multi-agent!")


if __name__ == "__main__":
    main()
>>>>>>> 6b83e37a6afa868cf2beabfed5e791403453804d
