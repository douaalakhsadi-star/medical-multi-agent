from fastapi import FastAPI

app = FastAPI()

@app.get("/medical-advice")
def medical_advice():

    return {
        "advice": "Repos, hydratation et surveillance des symptômes."
    }