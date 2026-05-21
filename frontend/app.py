import streamlit as st
import sys
import os

sys.path.append(os.path.abspath("."))

from backend.app.graph import graph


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