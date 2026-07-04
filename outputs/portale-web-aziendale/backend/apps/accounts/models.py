from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    ROLE_CHOICES = [
        ("visitor", "Visitor"),
        ("client", "Client"),
        ("editor", "Editor"),
        ("admin", "Admin"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    company = models.CharField(max_length=160, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="visitor")
    preferred_language = models.CharField(max_length=8, default="it")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"

