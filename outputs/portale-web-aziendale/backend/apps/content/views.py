from rest_framework import viewsets
from .models import FAQ, NewsletterSubscriber, Page, Project
from .serializers import FAQSerializer, NewsletterSubscriberSerializer, PageSerializer, ProjectSerializer


class PageViewSet(viewsets.ModelViewSet):
    queryset = Page.objects.all().order_by("slug")
    serializer_class = PageSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all().order_by("-published_at")
    serializer_class = ProjectSerializer


class FAQViewSet(viewsets.ModelViewSet):
    queryset = FAQ.objects.filter(is_published=True)
    serializer_class = FAQSerializer


class NewsletterSubscriberViewSet(viewsets.ModelViewSet):
    queryset = NewsletterSubscriber.objects.all().order_by("-created_at")
    serializer_class = NewsletterSubscriberSerializer

