from django.db import models


class Page(models.Model):
    STATUS_CHOICES = [("draft", "Draft"), ("published", "Published")]

    slug = models.SlugField(unique=True)
    title_it = models.CharField(max_length=180)
    title_en = models.CharField(max_length=180, blank=True)
    body_it = models.TextField()
    body_en = models.TextField(blank=True)
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=160, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title_it


class Project(models.Model):
    INDUSTRY_CHOICES = [
        ("saas", "SaaS"),
        ("retail", "Retail"),
        ("finance", "Finance"),
        ("health", "Health"),
        ("education", "Education"),
    ]

    name = models.CharField(max_length=160)
    client = models.CharField(max_length=160)
    industry = models.CharField(max_length=40, choices=INDUSTRY_CHOICES)
    summary = models.TextField()
    challenge = models.TextField()
    solution = models.TextField()
    result = models.TextField()
    impact_score = models.PositiveSmallIntegerField(default=75)
    featured = models.BooleanField(default=False)
    published_at = models.DateField()

    def __str__(self):
        return self.name


class FAQ(models.Model):
    question = models.CharField(max_length=240)
    answer = models.TextField()
    category = models.CharField(max_length=80, default="General")
    is_published = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "question"]

    def __str__(self):
        return self.question


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=120, blank=True)
    source = models.CharField(max_length=80, default="website")
    consent = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email

