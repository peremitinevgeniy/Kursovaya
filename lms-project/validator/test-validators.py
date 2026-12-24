from validators import validate_answer

def test_single():
    assert validate_answer(
        "single", "Python", "Python"
    ) is True

def test_multiple():
    assert validate_answer(
        "multiple",
        ["Python", "Java"],
        ["Java", "Python"]
    ) is True

def test_text():
    assert validate_answer(
        "text",
        "Столица России",
        "СТОЛИЦА РОССИИ"
    ) is True

def test_wrong_answer():
    assert validate_answer(
        "single", "Python", "Java"
    ) is False

if __name__ == "__main__":

    test_single()
    test_multiple()
    test_text()
    test_wrong_answer()

    print("Все тесты успешно пройдены!")