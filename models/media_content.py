from dataclasses import dataclass


@dataclass
class MediaContent:
    """
    Сущность контента.
    """

    content_id: int
    title: str
    platform: str
    date_time: str
    status: str
    budget: float
    priority: str = "Средний"

    def to_dict(self):
        return {
            "content_id": self.content_id,
            "title": self.title,
            "platform": self.platform,
            "date_time": self.date_time,
            "status": self.status,
            "budget": self.budget,
            "priority": self.priority
        }