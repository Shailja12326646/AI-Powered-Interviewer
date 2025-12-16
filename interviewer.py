import random

def generate_questions(skills):
    questions = []

    for skill in skills:
        questions.append(f"Explain the basics of {skill}.")
        questions.append(f"Where have you used {skill} in your projects?")

    questions.append("Tell me about a challenge you faced and how you solved it.")

    return questions[:5]


def evaluate_answer(answer):
    score = min(len(answer) // 20, 10)
    feedback = "Good answer." if score > 5 else "Try to explain with more depth."

    return score, feedback
