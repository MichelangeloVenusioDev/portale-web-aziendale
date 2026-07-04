from django.db.models import Count, Sum
from rest_framework import response, views, viewsets

from .models import AnalyticsEvent
from .serializers import AnalyticsEventSerializer


class AnalyticsEventViewSet(viewsets.ModelViewSet):
    queryset = AnalyticsEvent.objects.all().order_by("-created_at")
    serializer_class = AnalyticsEventSerializer


class MetricSummaryView(views.APIView):
    def get(self, request):
        totals = AnalyticsEvent.objects.values("event_type").annotate(
            count=Count("id"),
            value=Sum("value"),
        )
        by_language = AnalyticsEvent.objects.values("language").annotate(count=Count("id"))
        return response.Response(
            {
                "totals": list(totals),
                "by_language": list(by_language),
                "events": AnalyticsEvent.objects.count(),
            }
        )

