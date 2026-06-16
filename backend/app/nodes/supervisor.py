def supervisor(state):

    # Si pas encore de synthèse -> diagnostic
    if "diagnostic_summary" not in state:
        return {"next": "diagnostic_agent"}

    # Si le médecin n'a pas encore validé
    if "physician_treatment" not in state:
        return {"next": "physician_review"}

    # Sinon rapport final
    return {"next": "report_agent"}