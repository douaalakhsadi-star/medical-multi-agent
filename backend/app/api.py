from fastapi import FastAPI
from pydantic import BaseModel

from backend.app.graph import graph

app = FastAPI(title="Medical Multi-Agent System")


#  Requête patient
class PatientRequest(BaseModel):
    patient_case: str


#  Démarrer consultation
@app.post("/consultation/start")
def start_consultation(request: PatientRequest):

    result = graph.invoke({
        "patient_case": request.patient_case,
        "question_count": 0
    })

    return result


#  Rapport final
@app.get("/report")
def get_report():

    result = graph.invoke({
        "patient_case": "fièvre + toux",
        "question_count": 0
    })

    return {
        "report": result.get("final_report", "")
    }