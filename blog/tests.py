
from django.test import TestCase
from django.urls import reverse
from articles.models import Article


class BlogTests(TestCase):

    def setUp(self):
        self.article = Article.objects.create(
            title='Осенние игры',
            category='Осенние игры',
            description='Игры для дождливых вечеров',
            content='Подборка атмосферных игр.'
        )

    def test_home_page_opens(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.article.title)

    def test_article_page_opens(self):
        response = self.client.get(
            reverse('article_detail', args=[self.article.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.article.title)
