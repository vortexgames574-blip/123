from dataclasses import dataclass


@dataclass
class Statistics:
    """
    DTO для статистики.
    """

    total_projects: int
    total_budget: float
    completed_projects: int
    top_platform: str