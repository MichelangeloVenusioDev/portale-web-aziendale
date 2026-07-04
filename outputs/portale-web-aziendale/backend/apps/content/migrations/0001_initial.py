from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="FAQ",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("question", models.CharField(max_length=240)),
                ("answer", models.TextField()),
                ("category", models.CharField(default="General", max_length=80)),
                ("is_published", models.BooleanField(default=True)),
                ("order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["order", "question"]},
        ),
        migrations.CreateModel(
            name="NewsletterSubscriber",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("email", models.EmailField(max_length=254, unique=True)),
                ("name", models.CharField(blank=True, max_length=120)),
                ("source", models.CharField(default="website", max_length=80)),
                ("consent", models.BooleanField(default=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name="Page",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("slug", models.SlugField(unique=True)),
                ("title_it", models.CharField(max_length=180)),
                ("title_en", models.CharField(blank=True, max_length=180)),
                ("body_it", models.TextField()),
                ("body_en", models.TextField(blank=True)),
                ("seo_title", models.CharField(blank=True, max_length=70)),
                ("seo_description", models.CharField(blank=True, max_length=160)),
                (
                    "status",
                    models.CharField(
                        choices=[("draft", "Draft"), ("published", "Published")],
                        default="draft",
                        max_length=20,
                    ),
                ),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=160)),
                ("client", models.CharField(max_length=160)),
                (
                    "industry",
                    models.CharField(
                        choices=[
                            ("saas", "SaaS"),
                            ("retail", "Retail"),
                            ("finance", "Finance"),
                            ("health", "Health"),
                            ("education", "Education"),
                        ],
                        max_length=40,
                    ),
                ),
                ("summary", models.TextField()),
                ("challenge", models.TextField()),
                ("solution", models.TextField()),
                ("result", models.TextField()),
                ("impact_score", models.PositiveSmallIntegerField(default=75)),
                ("featured", models.BooleanField(default=False)),
                ("published_at", models.DateField()),
            ],
        ),
    ]

