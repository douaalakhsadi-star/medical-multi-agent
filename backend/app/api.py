from fastapi import FastAPI
from pydantic import BaseModel
<<<<<<< HEAD
import uuid
=======
>>>>>>> 6b83e37a6afa868cf2beabfed5e791403453804d

from backend.app.graph import graph

app = FastAPI(title="Medical Multi-Agent System")

<<<<<<< HEAD
# -----------------------------------
# MODELS
# -----------------------------------
=======

#  Requête patient
>>>>>>> 6b83e37a6afa868cf2beabfed5e791403453804d
class PatientRequest(BaseModel):
    patient_case: str


<<<<<<< HEAD
class SessionResponse(BaseModel):
    thread_id: str


class ResumeRequest(BaseModel):
    thread_id: str


# -----------------------------------
# EXISTING ENDPOINTS (NE PAS TOUCHER)
# -----------------------------------

=======
#  Démarrer consultation
>>>>>>> 6b83e37a6afa868cf2beabfed5e791403453804d
@app.post("/consultation/start")
def start_consultation(request: PatientRequest):

    result = graph.invoke({
        "patient_case": request.patient_case,
        "question_count": 0
    })

    return result


<<<<<<< HEAD
=======
#  Rapport final
>>>>>>> 6b83e37a6afa868cf2beabfed5e791403453804d
@app.get("/report")
def get_report():

    result = graph.invoke({
        "patient_case": "fièvre + toux",
        "question_count": 0
    })

    return {
        "report": result.get("final_report", "")
<<<<<<< HEAD
    }


# -----------------------------------
# NOUVEAUX ENDPOINTS PFE
# -----------------------------------

# 1. Start session
@app.post("/sessions/start", response_model=SessionResponse)
def start_session():
    return {
        "thread_id": str(uuid.uuid4())
    }


# 2. Resume consultation
@app.post("/consultation/resume")
def resume_consultation(data: ResumeRequest):
    return {
        "thread_id": data.thread_id,
        "status": "RESUMED",
        "message": "Consultation reprise avec succès"
    }


# 3. Get consultation by thread_id
@app.get("/consultation/{thread_id}")
def get_consultation(thread_id: str):
    return {
        "thread_id": thread_id,
        "status": "FOUND",
        "data": "Consultation simulée ou récupérée depuis le système"
    }


# 4. Get report by thread_id
@app.get("/consultation/{thread_id}/report")
def get_thread_report(thread_id: str):
    return {
        "thread_id": thread_id,
        "report": "Rapport médical généré pour ce thread"
=======
>>>>>>> 6b83e37a6afa868cf2beabfed5e791403453804d
    }