from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.shortcuts import render
from django.db import transaction
from django.core.exceptions import ValidationError

from .models import Quiz
from .services import check_with_flask

@require_POST
def quiz_list(request):
    quizzes = Quiz.objects.all()

    data = {
        "message": "Список тестов",
        "quizzes": [
            {
                "id": quiz.id,
                "title": quiz.title,
            }
            for quiz in quizzes
        ],
    }

    return JsonResponse(
        data,
        json_dumps_params={
            "ensure_ascii": False,
            "indent": 4,
        },
    )

    student_answer = request.POST.get("answer")

    if student_answer is None:
        return JsonResponse({"error": "Ответ не предоставлен"}, status=400)

    try:

        result = check_with_flask(
            question,
            student_answer
        )
    
    except Exception:
        return JsonResponse({"error": "Сервис проверки временно недоступен"}, status=503)
    
    if "score" not in result:
        return JsonResponse({"error": "Некорректный ответ сервиса проверки"}, status=502)
    
    if result["score"] not in (0, 1):
        return JsonResponse({"error": "Некорректная оценка"}, status=502)

    if not isinstance(result.get("is_correct"), bool):
        return JsonResponse({"error": "Некорректный результат проверки"}, status=502)
    
    if result["score"] !=int(result["is_correct"]):
        return JsonResponse({"error": "Результаты проверки не совпадают"}, status=502)
    
    with transaction.atomic():

        student_result = StudentResult.object.create(
            student=request.user,
            question=question,
        
        student_answer=student_answer,
                    score=result["score"],
                    checked=True
        )
    
    return JsonResponse({"result_id": student_result.id, "is_correct": result["is_correct"], "score": result["score"]})