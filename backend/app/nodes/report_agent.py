def report_agent(state):

    report = f"""
===================== RAPPORT FINAL =====================

 Patient :
{state.get('patient_case', '')}

 Synthèse clinique :
{state.get('diagnostic_summary', '')}

 Recommandation :
{state.get('interim_care', '')}

 Traitement médecin :
{state.get('physician_treatment', '')}

Ce système ne remplace pas une consultation médicale.
========================================================
"""

    return {
        "final_report": report
    }