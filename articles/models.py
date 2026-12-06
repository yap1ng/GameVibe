from django.conf import settings
from django.db import models


class Article(models.Model):
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    description = models.CharField(max_length=300)
    image = models.ImageField(upload_to="articles/", blank=True, null=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    tags = models.ManyToManyField("tags.Tag", blank=True, related_name="articles")

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="articles",
    )

    likes = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name="liked_articles",
        db_table="blog_article_likes",
    )

    saved_by = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name="saved_articles",
        db_table="blog_article_saved_by",
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-created_at"]
        db_table = "blog_article"
