from fastapi import FastAPI
from pydantic import BaseModel
import uuid

from backend.app.graph import graph

app = FastAPI(title="Medical Multi-Agent System")

# -----------------------------------
# MODELS
# -----------------------------------
class PatientRequest(BaseModel):
    patient_case: str


class SessionResponse(BaseModel):
    thread_id: str


class ResumeRequest(BaseModel):
    thread_id: str


# -----------------------------------
# EXISTING ENDPOINTS (NE PAS TOUCHER)
# -----------------------------------

@app.post("/consultation/start")
def start_consultation(request: PatientRequest):

    result = graph.invoke({
        "patient_case": request.patient_case,
        "question_count": 0
    })

    return result


@app.get("/report")
def get_report():

    result = graph.invoke({
        "patient_case": "fièvre + toux",
        "question_count": 0
    })

    return {
        "report": result.get("final_report", "")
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
    }