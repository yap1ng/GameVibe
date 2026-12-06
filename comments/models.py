from django.conf import settings
from django.db import models
from articles.models import Article


class Comment(models.Model):
    content = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    article = models.ForeignKey(
        Article, on_delete=models.CASCADE, related_name="comments"
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comments"
    )

    def __str__(self):
        return f"Комментарий от {self.author}"

    class Meta:
        ordering = ["created_at"]
        db_table = "blog_comment"
