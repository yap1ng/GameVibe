from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("blog", "0003_article_author_article_likes_article_saved_by_and_more"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.RemoveField(
                    model_name="comment",
                    name="article",
                ),
                migrations.RemoveField(
                    model_name="comment",
                    name="author",
                ),
                migrations.DeleteModel(
                    name="Article",
                ),
                migrations.DeleteModel(
                    name="Comment",
                ),
            ],
        ),
    ]
