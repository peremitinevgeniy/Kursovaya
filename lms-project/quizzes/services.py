import requests
from django.conf import settings

def check_with_flask(question, student_answer):
    
    url = settings.VALIDATOR_URL

    headers = {
        "X-API-Key":
        settings.VALIDATOR_API_KEY
    }

    payload = {
        "question_type":
        question.question_type,
        "correct_answer":
        question.correct_answer,
        "student_answer":
        student_answer
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers,
        timeout=5
    )

    response.raise_for_status()

    return response.json()