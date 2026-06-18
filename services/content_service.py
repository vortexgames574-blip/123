from models.media_content import MediaContent
from repository.content_repository import ContentRepository


class ContentService:

    def __init__(self):
        self.repo = ContentRepository()

    def create_content(
        self,
        title,
        platform,
        date_time,
        status,
        budget
    ):

        new_content = MediaContent(
            content_id=0,  # SQLite сам выдаст ID
            title=title,
            platform=platform,
            date_time=date_time,
            status=status,
            budget=float(budget)
        )

        self.repo.add(new_content)

        return new_content

    def delete_content(self, content_id):

        self.repo.delete(content_id)