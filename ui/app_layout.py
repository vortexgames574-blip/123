import flet as ft
from repository.content_repository import ContentRepository
from services.notification_service import NotificationService
from ui.sidebar.sidebar import Sidebar
from ui.dashboard.dashboard_view import DashboardView
from ui.kanban.kanban_view import KanbanView
from ui.analytics.analytics_view import AnalyticsView
from ui.users.users_view import UsersView
from ui.calendar.calendar_view import CalendarView
from ui.settings.settings_view import SettingsView

class AppLayout(ft.Row):
    def __init__(self, page: ft.Page, theme_manager, current_user):
        super().__init__()
        self.app_page = page
        self.theme_manager = theme_manager
        self.current_user = current_user
        self.expand = True
        self.spacing = 0

        repo = ContentRepository()
        contents = repo.get_all()
        notifications = NotificationService.get_notifications(contents)

        self.content_area = ft.Container(
            expand=True,
            padding=30,
            opacity=1,
            animate_opacity=300
        )

        self.sidebar = self._create_sidebar(notifications)

        self.controls = [self.sidebar, self.content_area]
        self.show_dashboard()

    def _create_sidebar(self, notifications):
        """Создаёт новый экземпляр бокового меню с актуальными уведомлениями"""
        return Sidebar(
            self.show_dashboard,
            self.show_kanban,
            self.show_analytics,
            self.show_calendar,
            self.show_users,
            self.show_settings,
            self.toggle_theme,
            self.current_user,
            notifications
        )

    def fade_to(self, control):
        self.content_area.opacity = 0
        self.app_page.update()
        self.content_area.content = control
        self.content_area.opacity = 1
        self.app_page.update()

    def reload_current_page(self):
        """Перезагружает текущую страницу и боковое меню (для обновления языка)"""
        # Обновляем уведомления (чтобы их текст тоже перевёлся)
        repo = ContentRepository()
        contents = repo.get_all()
        notifications = NotificationService.get_notifications(contents)

        # Пересоздаём sidebar
        self.sidebar = self._create_sidebar(notifications)
        # Обновляем список controls
        self.controls = [self.sidebar, self.content_area]

        # Обновляем текущую страницу
        current = self.content_area.content
        if isinstance(current, DashboardView):
            self.show_dashboard()
        elif isinstance(current, KanbanView):
            self.show_kanban()
        elif isinstance(current, CalendarView):
            self.show_calendar()
        elif isinstance(current, AnalyticsView):
            self.show_analytics()
        elif isinstance(current, UsersView):
            self.show_users()
        elif isinstance(current, SettingsView):
            self.show_settings()

        self.update()

    def show_dashboard(self, e=None):
        self.fade_to(DashboardView())

    def show_kanban(self, e=None):
        self.fade_to(KanbanView())

    def show_calendar(self, e=None):
        self.fade_to(CalendarView())

    def show_analytics(self, e=None):
        self.fade_to(AnalyticsView())

    def show_users(self, e=None):
        self.fade_to(UsersView())

    def show_settings(self, e=None):
        self.fade_to(SettingsView(self.app_page, self.theme_manager, self.reload_current_page))

    def toggle_theme(self, e=None):
        self.theme_manager.toggle_theme()