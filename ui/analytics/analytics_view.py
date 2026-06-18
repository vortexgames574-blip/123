import flet as ft
from repository.content_repository import ContentRepository
from ui.analytics.content_form import ContentForm
from ui.analytics.charts import RevenueChart
from core.translations import _
from datetime import datetime

class AnalyticsView(ft.Column):
    def __init__(self):
        super().__init__()
        self.expand = True
        self.repo = ContentRepository()
        self.build()

    def refresh_data(self):
        self.build()
        self.update()

    def build(self):
        contents = self.repo.get_all()
        # Топ-5 по бюджету
        sorted_contents = sorted(contents, key=lambda x: x.budget, reverse=True)[:5]
        table_rows = []
        for idx, c in enumerate(sorted_contents, 1):
            table_rows.append(ft.DataRow(cells=[
                ft.DataCell(ft.Text(str(idx))),
                ft.DataCell(ft.Text(c.title)),
                ft.DataCell(ft.Text(f"{c.budget:,.0f} ₽")),
            ]))
        top_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("#")),
                ft.DataColumn(ft.Text(_("title_label"))),
                ft.DataColumn(ft.Text(_("budget_label"))),
            ],
            rows=table_rows,
        )
        # Статистика по статусам
        status_counts = {}
        for c in contents:
            status_counts[c.status] = status_counts.get(c.status, 0) + 1
        status_bars = ft.Column([
            ft.Text(f"{status}: {count}", size=14) for status, count in status_counts.items()
        ])

        self.controls = [
            ft.Text(_("analytics_title"), size=34, weight=ft.FontWeight.BOLD),
            ft.ResponsiveRow([
                ft.Container(col=4, content=ContentForm(self.refresh_data)),
                ft.Container(col=8, content=RevenueChart(contents))
            ]),
            ft.Divider(),
            ft.Text("Топ-5 по бюджету", size=20, weight=ft.FontWeight.BOLD),
            top_table,
            ft.Divider(),
            ft.Text("Статусы контента", size=20, weight=ft.FontWeight.BOLD),
            status_bars,
        ]