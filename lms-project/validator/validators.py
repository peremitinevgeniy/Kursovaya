from abc import ABC, abstractmethod
from typing import Any


class BaseValidator(ABC):
    @abstractmethod
    def check_answer(self, correct: Any, student: Any) -> bool:
        """Проверяет ответ студента."""
        raise NotImplementedError


class SingleChoiceValidator(BaseValidator):
    def check_answer(self, correct: Any, student: Any) -> bool:
        return str(correct).strip() == str(student).strip()


class MultiChoiceValidator(BaseValidator):
    def check_answer(self, correct: Any, student: Any) -> bool:
        try:
            return sorted(correct) == sorted(student)
        except TypeError as error:
            raise TypeError(
                "Для вопроса с несколькими вариантами ответы "
                "должны быть итерируемыми объектами"
            ) from error


class TextValidator(BaseValidator):
    @staticmethod
    def normalize(text: Any) -> str:
        return " ".join(str(text).lower().split())

    def check_answer(self, correct: Any, student: Any) -> bool:
        return self.normalize(correct) == self.normalize(student)


def get_validator(question_type: str) -> BaseValidator:
    validators = {
        "single": SingleChoiceValidator(),
        "multiple": MultiChoiceValidator(),
        "text": TextValidator(),
    }

    try:
        return validators[question_type]
    except KeyError as error:
        raise ValueError(
            f"Неизвестный тип вопроса: {question_type!r}"
        ) from error


def validate_answer(
    question_type: str,
    correct_answer: Any,
    student_answer: Any,
) -> bool:
    validator = get_validator(question_type)

    return validator.check_answer(
        correct_answer,
        student_answer,
    )