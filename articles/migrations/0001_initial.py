import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models

class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ("blog", "0004_remove_comment_article_remove_comment_author_and_more"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.CreateModel(
                    name="Article",
                    fields=[
                        (
                            "id",
                            models.BigAutoField(
                                auto_created=True,
                                primary_key=True,
                                serialize=False,
                                verbose_name="ID",
                            ),
                        ),
                        ("title", models.CharField(max_length=200)),
                        ("category", models.CharField(max_length=100)),
                        ("description", models.CharField(max_length=300)),
                        (
                            "image",
                            models.ImageField(
                                blank=True, null=True, upload_to="articles/"
                            ),
                        ),
                        ("content", models.TextField()),
                        ("created_at", models.DateTimeField(auto_now_add=True)),
                        (
                            "author",
                            models.ForeignKey(
                                blank=True,
                                null=True,
                                on_delete=django.db.models.deletion.SET_NULL,
                                related_name="articles",
                                to=settings.AUTH_USER_MODEL,
                            ),
                        ),
                        (
                            "likes",
                            models.ManyToManyField(
                                blank=True,
                                db_table="blog_article_likes",
                                related_name="liked_articles",
                                to=settings.AUTH_USER_MODEL,
                            ),
                        ),
                        (
                            "saved_by",
                            models.ManyToManyField(
                                blank=True,
                                db_table="blog_article_saved_by",
                                related_name="saved_articles",
                                to=settings.AUTH_USER_MODEL,
                            ),
                        ),
                    ],
                    options={
                        "db_table": "blog_article",
                        "ordering": ["-created_at"],
                    },
                ),
            ],
        ),
    ]