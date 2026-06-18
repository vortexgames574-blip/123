from collections import Counter

from models.statistics import Statistics


class AnalyticsService:

    @staticmethod
    def calculate(contents):

        total_projects = len(contents)

        total_budget = sum(
            item.budget
            for item in contents
        )

        completed_projects = len(
            [
                item
                for item in contents
                if item.status == "Завершено"
            ]
        )

        platform_counter = Counter(
            item.platform
            for item in contents
        )

        top_platform = "-"

        if platform_counter:

            top_platform = (
                platform_counter
                .most_common(1)[0][0]
            )

        stats = Statistics(
            total_projects,
            total_budget,
            completed_projects,
            top_platform
        )

        stats.platform_data = dict(
            platform_counter
        )

        return stats