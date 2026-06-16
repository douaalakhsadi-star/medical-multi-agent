from backend.app.graph import graph

result = graph.invoke({
    "patient_case": "fièvre + toux + fatigue",
    "question_count": 0
})

print(result)