from datetime import datetime


class NotificationService:

    @staticmethod
    def get_notifications(contents):

        notifications = []

        today = datetime.now().date()

        for item in contents:

            try:
                content_date = datetime.strptime(
                    item.date_time,
                    "%d.%m.%Y"
                ).date()

            except:
                continue

            diff = (
                content_date - today
            ).days

            if diff < 0:

                notifications.append(
                    {
                        "type": "overdue",
                        "text": f"{item.title} — просрочено"
                    }
                )

            elif diff == 0:

                notifications.append(
                    {
                        "type": "today",
                        "text": f"{item.title} — сегодня"
                    }
                )

            elif diff == 1:

                notifications.append(
                    {
                        "type": "tomorrow",
                        "text": f"{item.title} — завтра"
                    }
                )

        return notifications