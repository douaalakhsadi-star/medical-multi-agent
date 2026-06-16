import streamlit as st
import sys
import os
<<<<<<< HEAD
import datetime
import uuid
import requests

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
=======
>>>>>>> 6b83e37a6afa868cf2beabfed5e791403453804d

sys.path.append(os.path.abspath("."))

from backend.app.graph import graph
<<<<<<< HEAD
from backend.app.crud import save_consultation

# -----------------------------------
# CONFIG PAGE
# -----------------------------------
st.set_page_config(
    page_title="Medical Multi-Agent System",
    layout="wide"
)

st.title("🩺 Medical Multi-Agent System")
st.markdown("Système d'analyse médicale ")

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
    password = st.text_input(
        "Mot de passe",
        type="password"
    )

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

patient_case = st.text_area(
    "Décrivez les symptômes du patient",
    height=150
)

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
                    st.error("Erreur lors de la communication avec l'API.")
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
# AFFICHAGE RESULTATS
# -----------------------------------
if st.session_state.consultation_result is not None:

    result = st.session_state.consultation_result

    st.markdown("---")
    st.header("📊 Résultats de la consultation")

    st.info(f"🆔 ID: {st.session_state.consultation_id}")
    st.info(f"📅 Date: {st.session_state.consultation_date}")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🧠 Diagnostic")
        st.info(result.get("diagnostic_summary", "Aucun diagnostic"))

    with col2:
        st.subheader("💊 Recommandation IA")
        st.success(result.get("interim_care", "Aucune recommandation"))

    st.markdown("---")
    st.subheader("💬 Étapes du raisonnement")

    for i, msg in enumerate(result.get("messages", [])):
        st.markdown(f"**Étape {i+1}:** {msg}")

# -----------------------------------
# VALIDATION MEDECIN
# -----------------------------------
st.markdown("---")
st.header("👨‍⚕️ Validation du médecin")

physician_input = st.text_area("Décision médicale finale", key="physician_input")
signature = st.text_input("Signature du médecin")

col1, col2 = st.columns(2)

approve = col1.button("✅ Approuver")
reject = col2.button("❌ Refuser")

if approve:
    st.session_state.status = "APPROUVÉ"

if reject:
    st.session_state.status = "REFUSÉ"

if st.session_state.status == "APPROUVÉ":
    st.success("✅ Rapport approuvé")

elif st.session_state.status == "REFUSÉ":
    st.error("❌ Rapport refusé")

else:
    st.warning("⏳ En attente de validation")

# -----------------------------------
# ORDONNANCE
# -----------------------------------
st.subheader("💊 Ordonnance")

if "prescription" not in st.session_state:
    st.session_state.prescription = "Paracétamol 1g / 8h\nRepos\nHydratation\nSuivi médical"

prescription = st.text_area(
    "Ordonnance médicale",
    value=st.session_state.prescription,
    key="prescription"
)

# -----------------------------------
# PDF FUNCTION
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
# GENERER RAPPORT FINAL
# -----------------------------------
if st.button("📥 Générer rapport final"):

    if st.session_state.consultation_result is None:
        st.error("Veuillez d'abord lancer la consultation.")
        st.stop()

    if signature.strip() == "":
        st.error("Veuillez saisir la signature du médecin.")
        st.stop()

    result = st.session_state.consultation_result

    final_report = f"""
==================== RAPPORT MÉDICAL ====================   

ID : {st.session_state.consultation_id}
DATE : {st.session_state.consultation_date}
STATUT : {st.session_state.status}

Patient :
{result.get("patient_case", "")}

Diagnostic IA :
{result.get("diagnostic_summary", "")}

Recommandation IA :
{result.get("interim_care", "")}

Décision médecin :
{physician_input}

Ordonnance :
{st.session_state.prescription}

Signature :
{signature}

========================================================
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

    st.success("Rapport généré avec succès")

    with open(file_path, "rb") as f:
        st.download_button(
            "📄 Télécharger PDF",
            data=f,
            file_name="rapport_medical.pdf"
        )

# -----------------------------------
# RAPPORT FINAL
# -----------------------------------
if st.session_state.final_report is not None:

    st.markdown("---")
    st.header("📄 Rapport Final")

    st.code(st.session_state.final_report)

# -----------------------------------
# HISTORIQUE
# -----------------------------------
st.sidebar.title("👨‍⚕️ Espace Médecin")

st.sidebar.success("🟢 Connecté")

st.sidebar.write("Utilisateur : doctor")

st.sidebar.markdown("---")

st.sidebar.title("📜 Historique")

for h in st.session_state.history:
    st.sidebar.write(f"🆔 {h['id']} | 📅 {h['date']}")

st.sidebar.info("Consultations enregistrées ")
st.sidebar.markdown("---")

if st.sidebar.button("🚪 Déconnexion"):

    st.session_state.authenticated = False
    st.session_state.consultation_result = None
    st.session_state.final_report = None

    st.rerun()
=======


st.set_page_config(
    page_title="Medical Multi-Agent System",
    layout="centered"
)

st.title("🩺 Medical Multi-Agent System")

patient_case = st.text_area(
    "Décrivez les symptômes du patient"
)

# -----------------------------
# Start consultation
# -----------------------------
if st.button("Démarrer consultation"):

    if patient_case.strip() == "":
        st.warning("Veuillez saisir les symptômes.")
        st.stop()

    # 🔥 Loading
    with st.spinner("Analyse médicale en cours avec Ollama..."):

        result = graph.invoke({
            "patient_case": patient_case,
            "question_count": 0
        })

    # -----------------------------
    # Questions
    # -----------------------------
    st.subheader("❓ Questions patient")

    for msg in result.get("messages", []):
        st.write("- ", msg)

    # -----------------------------
    # Synthèse
    # -----------------------------
    st.subheader("🧠 Synthèse clinique")

    st.write(result.get("diagnostic_summary", ""))

    # -----------------------------
    # Recommandation
    # -----------------------------
    st.subheader("💡 Recommandation intermédiaire")

    st.success(result.get("interim_care", ""))

    # -----------------------------
    # Human in the loop
    # -----------------------------
    st.subheader("👨‍⚕️ Validation médecin")

    physician_input = st.text_area(
        "Traitement ou conduite à tenir"
    )

    # -----------------------------
    # Final report
    # -----------------------------
    if st.button("Valider traitement médecin"):

        result["physician_treatment"] = physician_input

        st.subheader("📋 Rapport Final")

        st.text(result.get("final_report", ""))
>>>>>>> 6b83e37a6afa868cf2beabfed5e791403453804d
