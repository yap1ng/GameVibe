from django.urls import path
from . import views

urlpatterns = [
    path("article/create/", views.create_article, name="create_article"),
    path("article/<int:article_id>/edit/", views.edit_article, name="edit_article"),
    path(
        "article/<int:article_id>/delete/", views.delete_article, name="delete_article"
    ),
    path("article/<int:article_id>/like/", views.toggle_like, name="toggle_like"),
    path("article/<int:article_id>/save/", views.toggle_saved, name="toggle_saved"),
    path("saved/", views.saved_articles, name="saved_articles"),
    path("tag/<int:tag_id>/", views.articles_by_tag, name="articles_by_tag"),
]
