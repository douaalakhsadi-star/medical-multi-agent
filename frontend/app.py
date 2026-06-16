import streamlit as st
import sys
import os
import datetime
import uuid
import requests

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

sys.path.append(os.path.abspath("."))

from backend.app.crud import save_consultation


# -----------------------------------
# CONFIG PAGE
# -----------------------------------
st.set_page_config(
    page_title="Medical Multi-Agent System",
    layout="wide"
)

st.title("🩺 Medical Multi-Agent System")
st.markdown("Système d'analyse médicale intelligent")


# -----------------------------------
# SESSION STATE
# -----------------------------------
if "consultation_result" not in st.session_state:
    st.session_state.consultation_result = None

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "final_report" not in st.session_state:
    st.session_state.final_report = None

if "status" not in st.session_state:
    st.session_state.status = "EN ATTENTE"

if "history" not in st.session_state:
    st.session_state.history = []

if "consultation_id" not in st.session_state:
    st.session_state.consultation_id = None

if "consultation_date" not in st.session_state:
    st.session_state.consultation_date = None


# -----------------------------------
# AUTHENTIFICATION
# -----------------------------------
if not st.session_state.authenticated:

    st.title("🔐 Connexion Médecin")

    username = st.text_input("Nom d'utilisateur")
    password = st.text_input("Mot de passe", type="password")

    if st.button("Se connecter"):

        if username == "doctor" and password == "medical2026":
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Identifiants incorrects")

    st.stop()


# -----------------------------------
# INPUT PATIENT
# -----------------------------------
st.header("🧑‍⚕️ Informations Patient")

patient_case = st.text_area("Décrivez les symptômes du patient", height=150)


# -----------------------------------
# LANCER CONSULTATION
# -----------------------------------
if st.button("🚀 Démarrer consultation"):

    if patient_case.strip() == "":
        st.warning("Veuillez saisir les symptômes.")
    else:

        st.session_state.consultation_id = str(uuid.uuid4())[:8]
        st.session_state.consultation_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with st.spinner("Analyse IA en cours..."):

            try:
                response = requests.post(
                    "http://127.0.0.1:8000/consultation/start",
                    json={"patient_case": patient_case}
                )

                if response.status_code != 200:
                    st.error("Erreur API backend")
                    st.stop()

                result = response.json()

                st.session_state.consultation_result = result

                st.session_state.history.append({
                    "id": st.session_state.consultation_id,
                    "date": st.session_state.consultation_date,
                    "patient": patient_case[:30]
                })

                st.success("Analyse terminée")

            except Exception as e:
                st.error(f"Erreur API : {e}")


# -----------------------------------
# RESULTATS
# -----------------------------------
if st.session_state.consultation_result is not None:

    result = st.session_state.consultation_result

    st.markdown("---")
    st.header("📊 Résultats")

    st.info(f"ID: {st.session_state.consultation_id}")
    st.info(f"Date: {st.session_state.consultation_date}")

    st.subheader("🧠 Diagnostic")
    st.info(result.get("diagnostic_summary", ""))

    st.subheader("💊 Recommandation")
    st.success(result.get("interim_care", ""))

    st.subheader("💬 Raisonnement")
    for i, msg in enumerate(result.get("messages", [])):
        st.write(f"{i+1}. {msg}")


# -----------------------------------
# VALIDATION MEDECIN
# -----------------------------------
st.markdown("---")
st.header("👨‍⚕️ Validation médecin")

physician_input = st.text_area("Décision finale")
signature = st.text_input("Signature")

col1, col2 = st.columns(2)

approve = col1.button("✅ Approuver")
reject = col2.button("❌ Refuser")

if approve:
    st.session_state.status = "APPROUVÉ"

if reject:
    st.session_state.status = "REFUSÉ"

st.write("Statut:", st.session_state.status)


# -----------------------------------
# ORDONNANCE
# -----------------------------------
st.subheader("💊 Ordonnance")

if "prescription" not in st.session_state:
    st.session_state.prescription = "Paracétamol 1g / 8h"

prescription = st.text_area("Ordonnance", value=st.session_state.prescription)


# -----------------------------------
# PDF
# -----------------------------------
def generate_pdf(content):
    pdf_file = "rapport_medical.pdf"
    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()
    story = []

    for line in content.split("\n"):
        story.append(Paragraph(line, styles["Normal"]))
        story.append(Spacer(1, 8))

    doc.build(story)
    return pdf_file


# -----------------------------------
# GENERATE REPORT
# -----------------------------------
if st.button("📥 Générer rapport"):

    if st.session_state.consultation_result is None:
        st.error("Aucune consultation")
        st.stop()

    if signature.strip() == "":
        st.error("Signature requise")
        st.stop()

    result = st.session_state.consultation_result

    final_report = f"""
RAPPORT MÉDICAL

ID: {st.session_state.consultation_id}
DATE: {st.session_state.consultation_date}
STATUT: {st.session_state.status}

DIAGNOSTIC:
{result.get("diagnostic_summary", "")}

RECOMMANDATION:
{result.get("interim_care", "")}

DECISION:
{physician_input}

ORDONNANCE:
{prescription}

SIGNATURE:
{signature}
"""

    st.session_state.final_report = final_report

    save_consultation(
        patient_case=result.get("patient_case", ""),
        diagnostic_summary=result.get("diagnostic_summary", ""),
        interim_care=result.get("interim_care", ""),
        physician_treatment=physician_input,
        final_report=final_report
    )

    file_path = generate_pdf(final_report)

    st.success("Rapport généré")

    with open(file_path, "rb") as f:
        st.download_button("Télécharger PDF", f, file_name="rapport.pdf")


# -----------------------------------
# HISTORY
# -----------------------------------
st.sidebar.title("📜 Historique")

for h in st.session_state.history:
    st.sidebar.write(f"{h['id']} | {h['date']}")


# -----------------------------------
# LOGOUT
# -----------------------------------
if st.sidebar.button("🚪 Déconnexion"):
    st.session_state.authenticated = False
    st.session_state.consultation_result = None
    st.session_state.final_report = None
    st.rerun()