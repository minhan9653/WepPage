from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Inquiry",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=50, verbose_name="이름")),
                ("email", models.EmailField(max_length=254, verbose_name="이메일")),
                ("phone", models.CharField(blank=True, max_length=30, verbose_name="연락처")),
                ("project_type", models.CharField(blank=True, max_length=100, verbose_name="홈페이지 종류")),
                ("budget", models.CharField(blank=True, max_length=100, verbose_name="예상 예산")),
                ("message", models.TextField(verbose_name="문의 내용")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="접수 일시")),
            ],
            options={
                "verbose_name": "제작 문의",
                "verbose_name_plural": "제작 문의",
                "ordering": ["-created_at"],
            },
        ),
    ]

