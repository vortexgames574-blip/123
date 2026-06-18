class ValidationService:

    @staticmethod
    def validate_content(
        title,
        platform,
        budget
    ):
        """
        Проверка данных формы.
        """

        if not title.strip():
            return False, "Введите название"

        if not platform:
            return False, "Выберите платформу"

        try:
            float(budget)
        except ValueError:
            return False, "Бюджет должен быть числом"

        return True, ""