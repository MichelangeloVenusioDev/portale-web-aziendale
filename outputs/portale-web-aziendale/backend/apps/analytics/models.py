from django.db import models


class AnalyticsEvent(models.Model):
    EVENT_TYPES = [
        ("page_view", "Page view"),
        ("signup", "Signup"),
        ("newsletter", "Newsletter"),
        ("lead", "Lead"),
        ("download", "Download"),
    ]

    event_type = models.CharField(max_length=40, choices=EVENT_TYPES)
    page = models.CharField(max_length=160, blank=True)
    language = models.CharField(max_length=8, default="it")
    value = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.event_type} - {self.page or 'global'}"

