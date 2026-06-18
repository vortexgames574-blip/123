import flet as ft
from database.database import initialize_database
from database.user_database import initialize_users
from database.file_database import initialize_files
from core.theme_manager import ThemeManager
from ui.app_layout import AppLayout
from ui.auth.login_view import LoginView

def main(page: ft.Page):
    initialize_database()
    initialize_users()
    initialize_files()
    page.title = "Content Manager Pro"
    page.padding = 0
    page.window_width = 1440
    page.window_height = 900
    page.theme_mode = ft.ThemeMode.DARK
    theme_manager = ThemeManager(page)

    def login_success(user):
        page.clean()
        layout = AppLayout(page, theme_manager, user)
        page.add(layout)
        page.update()

    login_view = LoginView(login_success)
    page.add(
        ft.Row(
            controls=[login_view],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True
        )
    )
    page.update()

if __name__ == "__main__":
    ft.app(main)   # исправлено: убрано target=