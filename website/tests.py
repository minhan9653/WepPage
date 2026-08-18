from django.test import TestCase
from django.urls import reverse

from .models import Inquiry


class PageTests(TestCase):
    def test_pages_open(self):
        page_names = ["home", "service", "portfolio", "pricing", "faq", "contact"]

        for page_name in page_names:
            with self.subTest(page=page_name):
                response = self.client.get(reverse(f"website:{page_name}"))
                self.assertEqual(response.status_code, 200)

    def test_contact_saves_inquiry(self):
        response = self.client.post(
            reverse("website:contact"),
            {
                "name": "홍길동",
                "email": "hello@example.com",
                "phone": "010-1234-5678",
                "project_type": "회사 소개 홈페이지",
                "budget": "300만원",
                "message": "제작 문의드립니다.",
            },
        )

        self.assertRedirects(response, reverse("website:contact_success"))
        self.assertEqual(Inquiry.objects.count(), 1)

