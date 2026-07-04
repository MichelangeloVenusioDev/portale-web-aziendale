from datetime import date, timedelta
from django.core.management.base import BaseCommand

from apps.analytics.models import AnalyticsEvent
from apps.content.models import FAQ, NewsletterSubscriber, Page, Project
from apps.workflows.models import WorkflowTask


class Command(BaseCommand):
    help = "Create demo data for the business portal."

    def handle(self, *args, **options):
        Page.objects.get_or_create(
            slug="home",
            defaults={
                "title_it": "Portale Web Aziendale",
                "title_en": "Corporate Web Portal",
                "body_it": "Hub digitale per contenuti, clienti, workflow e crescita.",
                "body_en": "A digital hub for content, clients, workflow and growth.",
                "seo_title": "Portale Web Aziendale | Demo",
                "seo_description": "Portale aziendale con dashboard, SEO, newsletter e case studies.",
                "status": "published",
            },
        )
        Project.objects.get_or_create(
            name="Atlas CRM Refresh",
            defaults={
                "client": "Atlas Group",
                "industry": "saas",
                "summary": "Ripensamento del portale cliente con onboarding guidato.",
                "challenge": "Processi frammentati e bassa visibilita sui lead.",
                "solution": "Dashboard unificata, automazioni e contenuti multilingua.",
                "result": "+38% conversioni demo e -24% tempo operativo.",
                "impact_score": 92,
                "featured": True,
                "published_at": date.today() - timedelta(days=20),
            },
        )
        Project.objects.get_or_create(
            name="Retail Knowledge Base",
            defaults={
                "client": "Nova Retail",
                "industry": "retail",
                "summary": "Centro contenuti SEO con FAQ e workflow editoriale.",
                "challenge": "Domande ripetitive e contenuti difficili da mantenere.",
                "solution": "Q&A, sezioni informative e pannello amministrativo.",
                "result": "-31% ticket ripetitivi e +19% traffico organico.",
                "impact_score": 86,
                "featured": False,
                "published_at": date.today() - timedelta(days=55),
            },
        )
        for idx, item in enumerate(
            [
                ("Come funziona la registrazione?", "Gli utenti possono creare un account e ricevere un profilo con ruolo."),
                ("Il sito supporta piu lingue?", "Si, i contenuti principali includono campi italiano/inglese."),
                ("Posso gestire la newsletter?", "Si, gli iscritti sono salvati e consultabili anche dall'admin Django."),
            ]
        ):
            FAQ.objects.get_or_create(question=item[0], defaults={"answer": item[1], "order": idx})

        NewsletterSubscriber.objects.get_or_create(email="demo@example.com", defaults={"name": "Demo User"})

        for event_type, page, value in [
            ("page_view", "home", 0),
            ("page_view", "projects", 0),
            ("newsletter", "home", 1),
            ("lead", "contact", 2400),
            ("signup", "register", 1),
        ]:
            AnalyticsEvent.objects.get_or_create(event_type=event_type, page=page, value=value)

        for title, status, priority in [
            ("Revisionare SEO homepage", "in_progress", 1),
            ("Pubblicare nuovo case study", "todo", 2),
            ("Validare traduzioni inglesi", "review", 1),
            ("Inviare newsletter mensile", "done", 3),
        ]:
            WorkflowTask.objects.get_or_create(
                title=title,
                defaults={"status": status, "priority": priority, "owner": "Marketing"},
            )

        self.stdout.write(self.style.SUCCESS("Demo data created."))

