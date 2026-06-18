import flet as ft
from collections import defaultdict
from core.translations import _

class RevenueChart(ft.Container):
    def __init__(self, contents):
        super().__init__()
        platform_income = defaultdict(float)
        for item in contents:
            platform_income[item.platform] += item.budget
        chart_items = []
        max_income = max(platform_income.values()) if platform_income else 1
        for platform, income in platform_income.items():
            percentage = income / max_income
            chart_items.append(
                ft.Column([
                    ft.Text(platform, weight=ft.FontWeight.BOLD),
                    ft.ProgressBar(value=percentage, height=12, color="#0078d4", bgcolor="#2a2d35"),
                    ft.Text(f"{income:,.0f} ₽")
                ], spacing=5)
            )
        self.content = ft.Card(
            content=ft.Container(
                padding=20,
                content=ft.Column([
                    ft.Text(_("revenue_by_platform"), size=22, weight=ft.FontWeight.BOLD),
                    *chart_items
                ], spacing=15)
            )
        )