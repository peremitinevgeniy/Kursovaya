from django.db import models
from django.conf import settings


class Quiz(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="Название теста"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Описание"
    )

    def __str__(self):
        return self.title

class Question(models.Model):

    SINGLE = 'single'
    MULTPLE = 'multiple'
    TEXT = 'text'

    QUESTION_TYPES = [
        (SINGLE, 'Выбор одного ответа'),
        (MULTPLE, 'Выбор нескольких ответов'),
        (TEXT, 'Текстовый ввод'),
    ]

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name='questions'
    )

    text = models.TextField(
        verbose_name="Текст вопроса"
    )

    question_type = models.CharField(
        max_length=20,
        choices=QUESTION_TYPES
    )

    correct_answer = models.JSONField()

    def __str__(self):
        return self.text

class StudentResult(models.Model):

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name='results'
    )

    student_answer = models.JSONField()

    score = models.PositiveSmallIntegerField(
        default=0
    )

    checked = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.student} - {self.question}"