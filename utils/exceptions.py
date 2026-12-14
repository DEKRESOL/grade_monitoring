class UniversityError(Exception):
    """Базовое исключение системы мониторинга успеваемости."""


class InvalidGradeError(UniversityError):
    """Выбрасывается при некорректном значении оценки."""


class StudentNotFoundError(UniversityError):
    """Выбрасывается, если студент не найден."""


class DuplicateIdError(UniversityError):
    """Выбрасывается при попытке добавить дубликат номера зачётной книжки."""