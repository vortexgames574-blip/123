from pathlib import Path

from openpyxl import Workbook


class ExportService:

    @staticmethod
    def export_contents(contents):

        workbook = Workbook()

        sheet = workbook.active

        sheet.title = "Contents"

        sheet.append(
            [
                "ID",
                "Название",
                "Платформа",
                "Дата",
                "Статус",
                "Бюджет"
            ]
        )

        for item in contents:

            sheet.append(
                [
                    item.content_id,
                    item.title,
                    item.platform,
                    item.date_time,
                    item.status,
                    item.budget
                ]
            )

        downloads_folder = (
            Path.home() / "Downloads"
        )

        file_name = (
            downloads_folder /
            "content_report.xlsx"
        )

        workbook.save(file_name)

        return str(file_name)