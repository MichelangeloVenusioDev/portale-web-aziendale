from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.accounts.views import ProfileViewSet, RegisterView
from apps.analytics.views import AnalyticsEventViewSet, MetricSummaryView
from apps.content.views import FAQViewSet, NewsletterSubscriberViewSet, PageViewSet, ProjectViewSet
from apps.workflows.views import WorkflowTaskViewSet

router = DefaultRouter()
router.register("profiles", ProfileViewSet)
router.register("pages", PageViewSet)
router.register("projects", ProjectViewSet)
router.register("faqs", FAQViewSet)
router.register("newsletter", NewsletterSubscriberViewSet)
router.register("analytics/events", AnalyticsEventViewSet)
router.register("workflows/tasks", WorkflowTaskViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/register/", RegisterView.as_view(), name="register"),
    path("api/metrics/summary/", MetricSummaryView.as_view(), name="metric-summary"),
    path("api/", include(router.urls)),
]

