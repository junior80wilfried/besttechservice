from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path
from django.views.generic import RedirectView
from contact import views as contact_views

urlpatterns = [
    path("", RedirectView.as_view(url=f"{settings.STATIC_URL}site/index.html", permanent=False), name="home"),
    path(settings.ADMIN_PATH, admin.site.urls),
    path("api/", include("contact.urls")),
    path("inscription/", contact_views.register, name="inscription"),
    path("connexion/", contact_views.login_view, name="connexion"),
    path("deconnexion/", contact_views.logout_view, name="deconnexion"),
    path("tableau-de-bord/", contact_views.dashboard, name="tableau-de-bord"),
    path("candidature/nouvelle/", contact_views.application_create, name="candidature-nouvelle"),
    path("candidature/<int:pk>/", contact_views.application_detail, name="candidature-detail"),
    path("candidature/<int:pk>/modifier/", contact_views.application_edit, name="candidature-modifier"),
    path("portail/profil/", contact_views.profile_edit, name="profil-candidat"),
    path("portail/formations/", contact_views.formations, name="portail-formations"),
    path("portail/candidatures/", contact_views.candidatures, name="portail-candidatures"),
    path("portail/entretiens/", contact_views.entretiens, name="portail-entretiens"),
    path("portail/messagerie/", contact_views.messagerie, name="messagerie"),
    path("portail/messagerie/<int:conversation_id>/", contact_views.messagerie, name="messagerie-detail"),
    path("portail/notifications/", contact_views.notifications, name="notifications"),
    path("administration/", contact_views.admin_dashboard, name="admin-portal"),
    path("administration/candidatures/", contact_views.admin_applications, name="admin-candidatures"),
    path("administration/candidatures/<int:pk>/", contact_views.admin_application_detail, name="admin-candidature-detail"),
    path("administration/contacts/", contact_views.admin_contacts, name="admin-contacts"),
    path("administration/catalogue/", contact_views.admin_catalog, name="admin-catalogue"),
    path("administration/entretiens/", contact_views.admin_interviews, name="admin-entretiens"),
    path("mot-de-passe-oublie/", auth_views.PasswordResetView.as_view(
        template_name="contact/password_reset.html",
    ), name="password-reset"),
    path("mot-de-passe-envoye/", auth_views.PasswordResetDoneView.as_view(
        template_name="contact/password_reset_done.html",
    ), name="password_reset_done"),
    path("reinitialisation/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(
        template_name="contact/password_reset_confirm.html",
    ), name="password_reset_confirm"),
    path("mot-de-passe-reinitialise/", auth_views.PasswordResetCompleteView.as_view(
        template_name="contact/password_reset_complete.html",
    ), name="password_reset_complete"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
