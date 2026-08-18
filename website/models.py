from django.db import models


class Inquiry(models.Model):
    name = models.CharField("이름", max_length=50)
    email = models.EmailField("이메일")
    phone = models.CharField("연락처", max_length=30, blank=True)
    project_type = models.CharField("홈페이지 종류", max_length=100, blank=True)
    budget = models.CharField("예상 예산", max_length=100, blank=True)
    message = models.TextField("문의 내용")
    created_at = models.DateTimeField("접수 일시", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "제작 문의"
        verbose_name_plural = "제작 문의"

    def __str__(self):
        return f"{self.name} - {self.email}"

