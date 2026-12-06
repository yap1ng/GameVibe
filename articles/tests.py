from django.test import TestCase
from django.contrib.auth.models import User, Group
from django.urls import reverse
from .models import Article


class ArticleTests(TestCase):

    def setUp(self):
        self.author = User.objects.create_user(username="author", password="test12345")

        self.group = Group.objects.create(name="Authors")
        self.author.groups.add(self.group)

        self.user = User.objects.create_user(username="user", password="test12345")

        self.article = Article.objects.create(
            title="Test Article",
            category="Games",
            description="Test description",
            content="Test content",
            author=self.author,
        )

    def test_author_can_create_article(self):
        self.client.login(username="author", password="test12345")

        response = self.client.post(
            reverse("create_article"),
            {
                "title": "New Article",
                "category": "Games",
                "description": "Description",
                "content": "Content",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(Article.objects.filter(title="New Article").exists())

    def test_user_cannot_create_article(self):
        self.client.login(username="user", password="test12345")

        response = self.client.get(reverse("create_article"))

        self.assertEqual(response.status_code, 403)

    def test_user_can_like_article(self):
        self.client.login(username="user", password="test12345")

        response = self.client.post(reverse("toggle_like", args=[self.article.pk]))

        self.assertEqual(response.status_code, 302)
        self.assertTrue(self.article.likes.filter(pk=self.user.pk).exists())

    def test_user_can_save_article(self):
        self.client.login(username="user", password="test12345")

        response = self.client.post(reverse("toggle_saved", args=[self.article.pk]))

        self.assertEqual(response.status_code, 302)
        self.assertTrue(self.article.saved_by.filter(pk=self.user.pk).exists())

    def test_author_can_edit_own_article(self):
        self.client.login(username="author", password="test12345")

        response = self.client.get(reverse("edit_article", args=[self.article.pk]))

        self.assertEqual(response.status_code, 200)

    def test_user_cannot_edit_another_users_article(self):
        self.client.login(username="user", password="test12345")

        response = self.client.get(reverse("edit_article", args=[self.article.pk]))

        self.assertRedirects(
            response, reverse("article_detail", args=[self.article.pk])
        )

    def test_author_can_delete_own_article(self):
        self.client.login(username="author", password="test12345")

        response = self.client.post(reverse("delete_article", args=[self.article.pk]))

        self.assertRedirects(response, reverse("home"))
        self.assertFalse(Article.objects.filter(pk=self.article.pk).exists())

    def test_user_cannot_delete_another_users_article(self):
        self.client.login(username="user", password="test12345")

        response = self.client.post(reverse("delete_article", args=[self.article.pk]))

        self.assertRedirects(
            response, reverse("article_detail", args=[self.article.pk])
        )

        self.assertTrue(Article.objects.filter(pk=self.article.pk).exists())
