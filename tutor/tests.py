from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Course


class TutorTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("student", password="secret")
        self.course = Course.objects.create(
            title="Python Basics", slug="python-basics", description="Learn Python.", instructor=self.user
        )

    def test_home_lists_course(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Python Basics")

    def test_chat_requires_login(self):
        response = self.client.get(reverse("chat"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('chat')}")
