import flet as ft

from core.constants import *


class ThemeManager:
    """
    Управление темами приложения.
    """

    def __init__(self, page: ft.Page):
        self.page = page
        self.is_dark = True

        self.apply_theme()

    def toggle_theme(self):
        """
        Переключение темы.
        """

        self.is_dark = not self.is_dark
        self.apply_theme()

    def apply_theme(self):
        """
        Применение текущей темы.
        """

        if self.is_dark:
            self.page.theme_mode = ft.ThemeMode.DARK
            self.page.bgcolor = DARK_BG
        else:
            self.page.theme_mode = ft.ThemeMode.LIGHT
            self.page.bgcolor = LIGHT_BG

        self.page.update()