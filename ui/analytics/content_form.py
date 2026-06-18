import flet as ft
from services.validation_service import ValidationService
from services.content_service import ContentService
from core.translations import _

class ContentForm(ft.Card):
    def __init__(self, on_created):
        super().__init__()
        self.on_created = on_created
        self.service = ContentService()
        self.title_field = ft.TextField(label=_("title_label"))
        self.platform_field = ft.Dropdown(
            label=_("platform"),
            options=[
                ft.dropdown.Option(_("platform_kick")),
                ft.dropdown.Option(_("platform_youtube")),
                ft.dropdown.Option(_("platform_telegram")),
                ft.dropdown.Option(_("platform_twitch"))
            ]
        )
        self.date_field = ft.TextField(label=_("date_label"))
        self.budget_field = ft.TextField(label=_("budget_label"))
        self.status_field = ft.Dropdown(
            label=_("status_label"),
            value=_("status_idea"),
            options=[
                ft.dropdown.Option(_("status_idea")),
                ft.dropdown.Option(_("status_script")),
                ft.dropdown.Option(_("status_broadcasting")),
                ft.dropdown.Option(_("status_completed"))
            ]
        )
        self.content = ft.Container(
            padding=20,
            content=ft.Column([
                ft.Text(_("create_content"), size=22, weight=ft.FontWeight.BOLD),
                self.title_field, self.platform_field, self.date_field, self.budget_field, self.status_field,
                ft.FilledButton(_("add"), on_click=self.create_content)
            ])
        )

    def create_content(self, e):
        valid, message = ValidationService.validate_content(
            self.title_field.value,
            self.platform_field.value,
            self.budget_field.value
        )
        if not valid:
            e.page.snack_bar = ft.SnackBar(ft.Text(message))
            e.page.snack_bar.open = True
            self.title_field.value = ""
            self.platform_field.value = None
            self.date_field.value = ""
            self.budget_field.value = ""
            self.status_field.value = _("status_idea")
            e.page.update()
            return
        self.service.create_content(
            self.title_field.value,
            self.platform_field.value,
            self.date_field.value,
            self.status_field.value,
            self.budget_field.value
        )
        self.on_created()
        e.page.snack_bar = ft.SnackBar(ft.Text(_("content_created")))
        e.page.snack_bar.open = True
        e.page.update()