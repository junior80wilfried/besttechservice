from unittest.mock import patch

from django.conf import settings
from django.core import mail
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from django.contrib.auth.models import User

from .models import (
    CandidateProfile,
    CandidateNotification,
    ContactRequest,
    TrainingApplication,
)

SITE = "https://www.besttech.example"
VALID = {
    "name": "Jean Dupont, DSI", "company": "ACME (50 pers.)", "need": "audit",
    "email": "jean@acme.example", "phone": "", "course": "",
}


@override_settings(
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    CORS_ALLOWED_ORIGINS=[SITE],
    CONTACT_RECIPIENTS=["equipe@besttech.example"],
    CONTACT_AUTOREPLY=True,
    CONTACT_RATE_LIMIT=3,
)
class ContactApiTests(TestCase):
    def setUp(self):
        cache.clear()
        self.url = reverse("contact-create")

    def test_home_redirects_to_integrated_website(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], "/static/site/index.html")

    def post(self, data=None, **extra):
        return self.client.post(self.url, data if data is not None else VALID, HTTP_ORIGIN=SITE, **extra)

    def test_valid_request_is_saved_and_emailed(self):
        r = self.post()
        self.assertEqual(r.status_code, 201)
        self.assertTrue(r.json()["ok"])
        obj = ContactRequest.objects.get()
        self.assertTrue(obj.email_sent)
        self.assertEqual(len(mail.outbox), 2)
        self.assertEqual(mail.outbox[0].to, ["equipe@besttech.example"])
        self.assertEqual(mail.outbox[0].reply_to, ["jean@acme.example"])
        self.assertEqual(mail.outbox[1].to, ["jean@acme.example"])

    def test_phone_only_is_accepted_without_autoreply(self):
        r = self.post({**VALID, "email": "", "phone": "+237 681 28 53 18", "need": "formation", "course": "ccna"})
        self.assertEqual(r.status_code, 201)
        obj = ContactRequest.objects.get()
        self.assertEqual(obj.course, "ccna")
        self.assertEqual(len(mail.outbox), 1)

    def test_legacy_single_contact_field(self):
        data = {k: v for k, v in VALID.items() if k not in ("email", "phone")}
        self.assertEqual(self.post({**data, "contact": "681285318"}).status_code, 201)
        self.assertEqual(ContactRequest.objects.get().phone, "681285318")

    def test_missing_email_and_phone_is_rejected(self):
        r = self.post({**VALID, "email": ""})
        self.assertEqual(r.status_code, 400)
        self.assertIn("email", r.json()["errors"])
        self.assertEqual(ContactRequest.objects.count(), 0)

    def test_invalid_need_and_email_are_rejected(self):
        self.assertEqual(self.post({**VALID, "need": "hack"}).status_code, 400)
        self.assertEqual(self.post({**VALID, "email": "pas-un-mail"}).status_code, 400)

    def test_unknown_course_is_ignored(self):
        self.assertEqual(self.post({**VALID, "course": "<script>"}).status_code, 201)
        self.assertEqual(ContactRequest.objects.get().course, "")

    def test_honeypot_saves_nothing(self):
        r = self.post({**VALID, "_gotcha": "bot"})
        self.assertEqual(r.status_code, 201)
        self.assertEqual(ContactRequest.objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)

    def test_foreign_origin_is_rejected(self):
        r = self.client.post(self.url, VALID, HTTP_ORIGIN="https://evil.example")
        self.assertEqual(r.status_code, 403)

    def test_rate_limit(self):
        codes = [self.post().status_code for _ in range(5)]
        self.assertEqual(codes, [201, 201, 201, 429, 429])

    def test_email_failure_keeps_the_request(self):
        with patch("contact.views.send_notification", side_effect=OSError("smtp down")):
            r = self.post()
        self.assertEqual(r.status_code, 201)
        self.assertFalse(ContactRequest.objects.get().email_sent)

    def test_json_payload(self):
        r = self.client.post(self.url, VALID, content_type="application/json", HTTP_ORIGIN=SITE)
        self.assertEqual(r.status_code, 201)

    def test_get_not_allowed_and_health(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)
        self.assertEqual(self.client.get(reverse("health")).json(), {"status": "ok"})


class PublicStaticPageTests(TestCase):
    PAGES = (
        "index.html", "expertises.html", "academy.html", "catalogue.html",
        "methode.html", "blog.html", "evenements.html", "contact.html",
        "formation-ccna.html", "formation-ccnp.html", "formation-devnet.html",
        "formation-ccna-security.html", "formation-cyberops.html",
        "formation-ethical-hacker.html", "formation-cybersecurity-foundations.html",
    )

    def test_public_pages_are_served(self):
        static_dir = settings.BASE_DIR / "static" / "site"
        for page in self.PAGES:
            with self.subTest(page=page):
                self.assertTrue((static_dir / page).is_file(), f"Page manquante : {page}")


class CandidateAccountTests(TestCase):
    def setUp(self):
        self.password = "MotDePasseTest-2026!"
        self.user = User.objects.create_user(
            username="candidat@example.com",
            email="candidat@example.com",
            first_name="Jean",
            last_name="Dupont",
            password=self.password,
        )
        CandidateProfile.objects.create(user=self.user, phone="+237681285318", organization="ACME")

    def test_registration_creates_user_profile_and_session(self):
        response = self.client.post(reverse("inscription"), {
            "first_name": "Marie",
            "last_name": "Nkou",
            "email": "marie@example.com",
            "phone": "+237699000000",
            "organization": "BestCorp",
            "password1": "Inscription2026!",
            "password2": "Inscription2026!",
        })
        self.assertEqual(response.status_code, 302)
        user = User.objects.get(email="marie@example.com")
        self.assertEqual(user.username, "marie@example.com")
        self.assertTrue(CandidateProfile.objects.filter(user=user, phone="+237699000000").exists())
        self.assertTrue("_auth_user_id" in self.client.session)

    def test_login_redirects_to_dashboard(self):
        response = self.client.post(reverse("connexion"), {
            "username": "candidat@example.com",
            "password": self.password,
        })
        self.assertRedirects(response, reverse("tableau-de-bord"))
        self.assertTrue("_auth_user_id" in self.client.session)

    def test_login_rejects_external_next_redirect(self):
        response = self.client.post(reverse("connexion"), {
            "username": "candidat@example.com",
            "password": self.password,
            "next": "https://evil.example/steal",
        })
        self.assertRedirects(response, reverse("tableau-de-bord"))

    def test_application_is_owned_by_logged_in_user(self):
        self.client.login(username="candidat@example.com", password=self.password)
        response = self.client.post(reverse("candidature-nouvelle"), {
            "course": "ccna",
            "level": "Licence informatique",
            "motivation": "Je souhaite renforcer mes compétences réseau.",
            "phone": "+237681285318",
            "organization": "ACME",
        })
        application = TrainingApplication.objects.get()
        self.assertRedirects(response, reverse("candidature-detail", args=[application.pk]))
        self.assertEqual(application.user, self.user)

    def test_candidate_cannot_view_another_application(self):
        application = TrainingApplication.objects.create(
            user=self.user,
            course="ccna",
            level="Licence",
            motivation="Objectif professionnel",
            phone="+237681285318",
        )
        other = User.objects.create_user(username="autre@example.com", password="Autre2026!")
        self.client.login(username="autre@example.com", password="Autre2026!")
        response = self.client.get(reverse("candidature-detail", args=[application.pk]))
        self.assertEqual(response.status_code, 404)

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("tableau-de-bord"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("connexion"), response["Location"])

    def test_dashboard_shows_candidate_summary(self):
        self.client.login(username="candidat@example.com", password=self.password)
        TrainingApplication.objects.create(
            user=self.user,
            course="ccna",
            level="Licence",
            motivation="Objectif réseau",
            phone="+237681285318",
        )
        response = self.client.get(reverse("tableau-de-bord"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Bienvenue, Jean.")
        self.assertContains(response, "Formations disponibles")
        self.assertContains(response, "Comment ça se passe")

    def test_portal_secondary_pages_require_login(self):
        for route_name in (
            "portail-formations",
            "portail-candidatures",
            "portail-entretiens",
            "messagerie",
            "notifications",
            "profil-candidat",
        ):
            with self.subTest(route_name=route_name):
                response = self.client.get(reverse(route_name))
                self.assertEqual(response.status_code, 302)

    def test_dashboard_shows_no_fake_open_session(self):
        self.client.login(username="candidat@example.com", password=self.password)
        response = self.client.get(reverse("tableau-de-bord"))
        self.assertContains(response, "Aucune session ouverte pour le moment.")

    def test_password_reset_page_is_available(self):
        response = self.client.get(reverse("password-reset"))
        self.assertEqual(response.status_code, 200)

    def test_application_rejects_disallowed_or_oversized_files(self):
        from .forms import TrainingApplicationForm

        invalid = SimpleUploadedFile("programme.exe", b"x" * 100, content_type="application/octet-stream")
        form = TrainingApplicationForm({
            "course": "ccna",
            "level": "Licence",
            "motivation": "Objectif professionnel",
            "phone": "+237681285318",
            "organization": "ACME",
        }, {"cv": invalid})
        self.assertFalse(form.is_valid())
        self.assertIn("cv", form.errors)


class AdministrationTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            username="admin@example.com",
            email="admin@example.com",
            password="AdminTest2026!",
        )
        self.candidate = User.objects.create_user(
            username="candidat-admin@example.com",
            email="candidat-admin@example.com",
            first_name="Amina",
            password="CandidatTest2026!",
        )
        self.application = TrainingApplication.objects.create(
            user=self.candidate,
            course="ccna",
            level="Licence",
            motivation="Développer mes compétences réseau",
            phone="+237681285318",
        )
        self.client.login(username="admin@example.com", password="AdminTest2026!")

    def test_admin_can_change_application_status_in_bulk(self):
        response = self.client.post("/admin/contact/trainingapplication/", {
            "action": "mark_accepted",
            "_selected_action": [str(self.application.pk)],
        })
        self.assertEqual(response.status_code, 302)
        self.application.refresh_from_db()
        self.assertEqual(self.application.status, TrainingApplication.Status.ACCEPTED)
        notification = CandidateNotification.objects.get(user=self.candidate)
        self.assertEqual(notification.type, CandidateNotification.Type.STATUS)
        self.assertIn("Candidature acceptée", notification.body)

    def test_admin_application_csv_export(self):
        response = self.client.post("/admin/contact/trainingapplication/", {
            "action": "export_applications_csv",
            "_selected_action": [str(self.application.pk)],
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/csv; charset=utf-8")
        self.assertIn("candidatures-besttech.csv", response["Content-Disposition"])
        self.assertContains(response, "candidat-admin@example.com")

    def test_custom_admin_dashboard_is_available_to_staff(self):
        response = self.client.get(reverse("admin-portal"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Administration BestTech")

    def test_custom_application_detail_updates_status_and_notifies(self):
        response = self.client.post(
            reverse("admin-candidature-detail", args=[self.application.pk]),
            {"status": TrainingApplication.Status.IN_REVIEW, "internal_note": "Dossier vérifié"},
        )
        self.assertRedirects(response, reverse("admin-candidature-detail", args=[self.application.pk]))
        self.application.refresh_from_db()
        self.assertEqual(self.application.status, TrainingApplication.Status.IN_REVIEW)
        self.assertEqual(self.application.internal_note, "Dossier vérifié")
        self.assertTrue(CandidateNotification.objects.filter(
            user=self.candidate,
            type=CandidateNotification.Type.STATUS,
        ).exists())

    def test_custom_admin_is_forbidden_to_regular_candidates(self):
        candidate = User.objects.create_user(
            username="simple-candidat@example.com",
            password="CandidatTest2026!",
        )
        self.client.login(username="simple-candidat@example.com", password="CandidatTest2026!")
        response = self.client.get(reverse("admin-portal"))
        self.assertEqual(response.status_code, 302)
