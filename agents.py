from llm import llm


def diagnostic_agent(patient_case):

    prompt = f"""
Tu es un assistant d'analyse médicale à but éducatif.

Analyse les symptômes suivants et donne une hypothèse générale.

Symptômes :
{patient_case}

Réponds au format :

Diagnostic probable:
...

Niveau de gravité:
...

Causes possibles:
- ...
- ...

Recommandations générales:
- ...
- ...
"""

    response = llm.invoke(prompt)
    return response.content


def treatment_agent(patient_case):

    prompt = f"""
Analyse ce cas :

{patient_case}

Donne :

Soins immédiats :
- ...

Traitement recommandé :
- ...

Conseils :
- ...
"""

    response = llm.invoke(prompt)
    return response.content


def report_agent(patient_case):

    prompt = f"""
Génère un rapport médical structuré pour :

{patient_case}

Format :

Résumé :
...

Analyse :
...

Recommandations :
...

Conclusion :
...
"""

    response = llm.invoke(prompt)
    return response.content