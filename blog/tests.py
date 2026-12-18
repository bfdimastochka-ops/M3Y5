from datetime import datetime, timezone as dt_timezone

from django.test import TestCase
from django.urls import reverse

from .models import Post


class PostListViewTests(TestCase):
    def test_post_list_empty(self):
        response = self.client.get(reverse('post_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'blog/post_list.html')
        self.assertContains(response, 'Поки що немає жодного поста.')

    def test_post_list_displays_posts(self):
        published = datetime(2026, 12, 18, 12, 30, tzinfo=dt_timezone.utc)
        post = Post.objects.create(
            title='Перший пост',
            content='Текст першого поста у блозі.',
            published_date=published,
        )

        response = self.client.get(reverse('post_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, post.title)
        self.assertContains(response, '18.12.2026 12:30')
        self.assertContains(response, post.content)
