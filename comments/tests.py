from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from articles.models import Article
from .models import Comment


class CommentTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='user',
            password='test12345'
        )

        self.article = Article.objects.create(
            title='Test Article',
            category='Games',
            description='Description',
            content='Content',
            author=self.user
        )

    def test_user_can_add_comment(self):
        self.client.login(username='user', password='test12345')

        response = self.client.post(
            reverse('add_comment', args=[self.article.pk]),
            {'content': 'Great article!'}
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Comment.objects.count(), 1)

    def test_guest_cannot_add_comment(self):
        response = self.client.post(
            reverse('add_comment', args=[self.article.pk]),
            {'content': 'Great article!'}
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Comment.objects.count(), 0)