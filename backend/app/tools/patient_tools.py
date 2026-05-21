QUESTIONS = [
    "Depuis quand avez-vous les symptômes ?",
    "Avez-vous de la fièvre ?",
    "Avez-vous une toux ?",
    "Avez-vous des douleurs ?",
    "Avez-vous des maladies chroniques ?"
]

def get_question(index: int):

    if index < len(QUESTIONS):
        return QUESTIONS[index]

    return None