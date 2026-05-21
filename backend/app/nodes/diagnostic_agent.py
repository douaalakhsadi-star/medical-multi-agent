from backend.app.tools.patient_tools import get_question
from backend.app.llm import llm


def diagnostic_agent(state):

    count = state.get("question_count", 0)

    # 🔹 Poser les 5 questions
    if count < 5:

        question = get_question(count)

        return {
            "messages": [question],
            "question_count": count + 1
        }

    # 🔹 Génération IA avec Ollama
    patient_case = state.get("patient_case", "")

    prompt = f"""
    Tu es un assistant médical académique.

    Cas patient :
    {patient_case}

    Donne :
    - une synthèse clinique préliminaire
    - une recommandation prudente

    IMPORTANT :
    Ce système ne remplace pas une consultation médicale.
    """

    response = llm.invoke(prompt)

    return {
        "diagnostic_summary": response.content,
        "interim_care": "Repos + hydratation + surveillance"
    }