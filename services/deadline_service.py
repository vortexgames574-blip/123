from datetime import datetime
from datetime import timedelta


class DeadlineService:

    @staticmethod
    def calculate(contents):

        now = datetime.now()

        overdue = 0
        today = 0
        week = 0

        for item in contents:

            if item.status == "Завершено":
                continue

            try:

                content_date = datetime.strptime(
                    item.date_time,
                    "%d.%m.%Y %H:%M"
                )

            except ValueError:
                continue

            if content_date < now:
                overdue += 1

            if content_date.date() == now.date():
                today += 1

            if now <= content_date <= now + timedelta(days=7):
                week += 1

        return {
            "overdue": overdue,
            "today": today,
            "week": week
        }