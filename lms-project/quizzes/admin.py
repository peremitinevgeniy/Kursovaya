from django.contrib import admin
from .models import Quiz, Question, StudentResult

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):

    list_display = ("id", "title")

    search_fields = ("title",)

    inlines = [QuestionInline]

@admin.register(StudentResult)
class StudentResultAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "student",
        "question",
        "score",
        "checked"
    )

# Register your models here.
