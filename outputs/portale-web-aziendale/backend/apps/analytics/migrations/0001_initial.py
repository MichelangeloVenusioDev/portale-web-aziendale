from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="AnalyticsEvent",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                (
                    "event_type",
                    models.CharField(
                        choices=[
                            ("page_view", "Page view"),
                            ("signup", "Signup"),
                            ("newsletter", "Newsletter"),
                            ("lead", "Lead"),
                            ("download", "Download"),
                        ],
                        max_length=40,
                    ),
                ),
                ("page", models.CharField(blank=True, max_length=160)),
                ("language", models.CharField(default="it", max_length=8)),
                ("value", models.DecimalField(decimal_places=2, default=0, max_digits=10)),
                ("metadata", models.JSONField(blank=True, default=dict)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
    ]

