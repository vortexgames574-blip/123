import json

class Translator:
    _instance = None
    _current_lang = "ru"
    _translations = {
        "ru": {
            "app_title": "Content Manager Pro",
            "login": "Логин",
            "password": "Пароль",
            "auth_title": "Авторизация",
            "invalid_credentials": "Неверный логин или пароль",
            "logout": "Выход",
            "settings": "Настройки",
            "language": "Язык",
            "language_changed": "Язык изменён",
            "dark_theme": "Тёмная тема",
            "save": "Сохранить",
            "cancel": "Отмена",
            "delete": "Удалить",
            "edit": "Редактировать",
            "create": "Создать",
            "add": "Добавить",
            "search": "Поиск по названию",
            "notifications": "Уведомления",
            "next_stage": "Следующий этап",
            "change_role": "Сменить роль",
            "user_management": "Управление пользователями",
            "create_user": "Создать пользователя",
            "role": "Роль",
            "username": "Логин",
            "user_label": "Пользователь",
            "dashboard": "Панель управления",
            "kanban_board": "Контент-план",
            "calendar": "Календарь",
            "analytics": "Аналитика",
            "users": "Пользователи",
            "mon": "ПН",
            "tue": "ВТ",
            "wed": "СР",
            "thu": "ЧТ",
            "fri": "ПТ",
            "sat": "СБ",
            "sun": "ВС",
            "analytics_title": "Аналитика",
            "revenue_by_platform": "Доход по платформам",
            "create_content": "Создание контента",
            "title_label": "Название",
            "platform": "Платформа",
            "date_label": "Дата",
            "budget_label": "Бюджет",
            "status_label": "Статус",
            "content_created": "Контент создан",
            "status_idea": "Идея",
            "status_script": "Сценарий",
            "status_broadcasting": "В эфире",
            "status_completed": "Завершено",
            "platform_kick": "Kick",
            "platform_youtube": "YouTube",
            "platform_telegram": "Telegram",
            "platform_twitch": "Twitch",
            "all_platforms": "Все",
            "total_projects": "Всего проектов",
            "budget": "Бюджет",
            "top_platform": "Топ платформа",
            "completed": "Выполнено",
            "overdue": "Просрочено",
            "today": "Сегодня",
            "this_week": "На этой неделе",
            "export_excel": "Экспорт Excel",
            "last_activities": "Последние активности",
            "content_by_platform": "Контент по платформам",
            "close": "Закрыть"
        },
        "en": {
            "app_title": "Content Manager Pro",
            "login": "Login",
            "password": "Password",
            "auth_title": "Authorization",
            "invalid_credentials": "Invalid login or password",
            "logout": "Logout",
            "settings": "Settings",
            "language": "Language",
            "language_changed": "Language changed",
            "dark_theme": "Dark theme",
            "save": "Save",
            "cancel": "Cancel",
            "delete": "Delete",
            "edit": "Edit",
            "create": "Create",
            "add": "Add",
            "search": "Search by title",
            "notifications": "Notifications",
            "next_stage": "Next stage",
            "change_role": "Change role",
            "user_management": "User management",
            "create_user": "Create user",
            "role": "Role",
            "username": "Username",
            "user_label": "User",
            "dashboard": "Dashboard",
            "kanban_board": "Kanban Board",
            "calendar": "Calendar",
            "analytics": "Analytics",
            "users": "Users",
            "mon": "MON",
            "tue": "TUE",
            "wed": "WED",
            "thu": "THU",
            "fri": "FRI",
            "sat": "SAT",
            "sun": "SUN",
            "analytics_title": "Analytics",
            "revenue_by_platform": "Revenue by platform",
            "create_content": "Create content",
            "title_label": "Title",
            "platform": "Platform",
            "date_label": "Date",
            "budget_label": "Budget",
            "status_label": "Status",
            "content_created": "Content created",
            "status_idea": "Idea",
            "status_script": "Script",
            "status_broadcasting": "Broadcasting",
            "status_completed": "Completed",
            "platform_kick": "Kick",
            "platform_youtube": "YouTube",
            "platform_telegram": "Telegram",
            "platform_twitch": "Twitch",
            "all_platforms": "All",
            "total_projects": "Total projects",
            "budget": "Budget",
            "top_platform": "Top platform",
            "completed": "Completed",
            "overdue": "Overdue",
            "today": "Today",
            "this_week": "This week",
            "export_excel": "Export Excel",
            "last_activities": "Last activities",
            "content_by_platform": "Content by platform",
            "close": "Close"
        }
    }

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._load_language()
        return cls._instance

    def _load_language(self):
        try:
            with open("lang_config.json", "r") as f:
                data = json.load(f)
                self._current_lang = data.get("language", "ru")
        except FileNotFoundError:
            self._current_lang = "ru"

    def _save_language(self):
        with open("lang_config.json", "w") as f:
            json.dump({"language": self._current_lang}, f)

    def get_text(self, key: str) -> str:
        return self._translations[self._current_lang].get(key, key)

    def set_language(self, lang: str) -> bool:
        if lang in self._translations:
            self._current_lang = lang
            self._save_language()
            return True
        return False

    @property
    def current_language(self):
        return self._current_lang

_translator = Translator()
def _(key):
    return _translator.get_text(key)