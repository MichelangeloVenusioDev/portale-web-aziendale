from django.contrib import admin
from .models import FAQ, NewsletterSubscriber, Page, Project


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ("title_it", "slug", "status", "updated_at")
    prepopulated_fields = {"slug": ("title_it",)}
    search_fields = ("title_it", "title_en", "body_it")
    list_filter = ("status",)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("name", "client", "industry", "impact_score", "featured", "published_at")
    list_filter = ("industry", "featured")
    search_fields = ("name", "client", "summary")


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("question", "category", "is_published", "order")
    list_filter = ("category", "is_published")
    search_fields = ("question", "answer")


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "name", "source", "consent", "created_at")
    search_fields = ("email", "name")

