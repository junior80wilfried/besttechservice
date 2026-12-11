import csv

from django.contrib import admin, messages
from django.db import transaction
from django.http import HttpResponse

from .models import (
    ApplicationDocument,
    CandidateProfile,
    CandidateNotification,
    Conversation,
    ConversationMessage,
    ContactRequest,
    Interview,
    TrainingApplication,
    TrainingProgram,
    TrainingSession,
)

admin.site.site_header = "BestTech IT — Administration"
admin.site.site_title = "BestTech IT"
admin.site.index_title = "Demandes reçues via le site"


def _safe(value):
    """Neutralise les formules Excel (=, +, -, @) dans l'export CSV."""
    text = "" if value is None else str(value)
    return "'" + text if text[:1] in ("=", "+", "-", "@") else text


@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ("created_at", "name", "company", "need", "course", "email", "phone", "status", "email_sent")
    list_editable = ("status",)
    list_filter = ("status", "need", "course", "created_at")
    search_fields = ("name", "company", "email", "phone")
    date_hierarchy = "created_at"
    readonly_fields = ("created_at", "ip_address", "user_agent", "email_sent")
    actions = ("mark_in_progress", "mark_done", "export_csv")

    @admin.action(description="Marquer comme « En cours »")
    def mark_in_progress(self, request, queryset):
        queryset.update(status=ContactRequest.Status.IN_PROGRESS)

    @admin.action(description="Marquer comme « Traitée »")
    def mark_done(self, request, queryset):
        queryset.update(status=ContactRequest.Status.DONE)

    @admin.action(description="Exporter la sélection en CSV")
    def export_csv(self, request, queryset):
        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = 'attachment; filename="demandes-besttech.csv"'
        response.write("\ufeff")  # BOM : accents corrects dans Excel
        writer = csv.writer(response, delimiter=";")
        writer.writerow(["Date", "Nom", "Entreprise", "Besoin", "Formation", "E-mail", "Téléphone", "Statut", "Note"])
        for r in queryset:
            writer.writerow([_safe(v) for v in (
                r.created_at.strftime("%Y-%m-%d %H:%M"), r.name, r.company, r.get_need_display(),
                r.get_course_display() if r.course else "", r.email, r.phone,
                r.get_status_display(), r.internal_note,
            )])
        return response


@admin.register(CandidateProfile)
class CandidateProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "organization", "city", "updated_at")
    search_fields = ("user__first_name", "user__last_name", "user__email", "phone", "organization")


class ApplicationDocumentInline(admin.TabularInline):
    model = ApplicationDocument
    extra = 0
    fields = ("name", "file", "required", "uploaded_at")
    readonly_fields = ("uploaded_at",)


class InterviewInline(admin.TabularInline):
    model = Interview
    extra = 0
    fields = ("scheduled_at", "modality", "location", "status", "notes")


@admin.register(TrainingApplication)
class TrainingApplicationAdmin(admin.ModelAdmin):
    list_display = ("created_at", "user", "course", "session", "phone", "status", "updated_at")
    list_editable = ("status",)
    list_filter = ("status", "course", "session", "created_at")
    search_fields = ("user__first_name", "user__last_name", "user__email", "phone", "organization")
    readonly_fields = ("created_at", "updated_at")
    list_select_related = ("user", "session", "session__program")
    inlines = (ApplicationDocumentInline, InterviewInline)
    actions = (
        "mark_in_review",
        "mark_documents",
        "mark_interview",
        "mark_accepted",
        "mark_rejected",
        "export_applications_csv",
    )
    fieldsets = (
        ("Candidature", {"fields": ("user", "course", "session", "level", "motivation", "phone", "organization", "cv", "diploma")}),
        ("Suivi", {"fields": ("status", "internal_note", "created_at", "updated_at")}),
    )

    def save_model(self, request, obj, form, change):
        previous_status = None
        if change:
            previous_status = TrainingApplication.objects.get(pk=obj.pk).status
        super().save_model(request, obj, form, change)
        if change and previous_status != obj.status:
            self._notify_status(obj)

    def _notify_status(self, application):
        CandidateNotification.objects.create(
            user=application.user,
            type=CandidateNotification.Type.STATUS,
            title="Statut de candidature mis à jour",
            body=f"Votre dossier est maintenant « {application.get_status_display()} ».",
            link=f"/candidature/{application.pk}/",
        )

    def _set_application_status(self, request, queryset, status, label):
        updated = 0
        with transaction.atomic():
            for application in queryset.select_related("user"):
                if application.status != status:
                    application.status = status
                    application.save(update_fields=["status", "updated_at"])
                    self._notify_status(application)
                    updated += 1
        if updated:
            self.message_user(request, f"{updated} dossier(s) mis à jour : {label}.", messages.SUCCESS)
        else:
            self.message_user(request, "Aucun dossier ne nécessitait cette modification.", messages.INFO)

    @admin.action(description="Mettre le statut à « Dossier à l'étude »")
    def mark_in_review(self, request, queryset):
        self._set_application_status(request, queryset, TrainingApplication.Status.IN_REVIEW, "dossier à l'étude")

    @admin.action(description="Demander des documents complémentaires")
    def mark_documents(self, request, queryset):
        self._set_application_status(request, queryset, TrainingApplication.Status.DOCUMENTS, "documents complémentaires demandés")

    @admin.action(description="Mettre le statut à « Entretien ou validation »")
    def mark_interview(self, request, queryset):
        self._set_application_status(request, queryset, TrainingApplication.Status.INTERVIEW, "entretien ou validation")

    @admin.action(description="Accepter les candidatures sélectionnées")
    def mark_accepted(self, request, queryset):
        self._set_application_status(request, queryset, TrainingApplication.Status.ACCEPTED, "candidature acceptée")

    @admin.action(description="Rejeter les candidatures sélectionnées")
    def mark_rejected(self, request, queryset):
        self._set_application_status(request, queryset, TrainingApplication.Status.REJECTED, "candidature non retenue")

    @admin.action(description="Exporter les candidatures sélectionnées en CSV")
    def export_applications_csv(self, request, queryset):
        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = 'attachment; filename="candidatures-besttech.csv"'
        response.write("\ufeff")
        writer = csv.writer(response, delimiter=";")
        writer.writerow([
            "Date", "Candidat", "E-mail", "Formation", "Session", "Téléphone",
            "Organisation", "Statut", "Note interne",
        ])
        for application in queryset.select_related("user", "session", "session__program"):
            writer.writerow([_safe(value) for value in (
                application.created_at.strftime("%Y-%m-%d %H:%M"),
                application.user.get_full_name() or application.user.username,
                application.user.email,
                application.get_course_display(),
                str(application.session) if application.session else "",
                application.phone,
                application.organization,
                application.get_status_display(),
                application.internal_note,
            )])
        return response


@admin.register(TrainingProgram)
class TrainingProgramAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "key", "level", "modality", "is_active")
    list_filter = ("is_active", "level", "modality", "category")
    search_fields = ("title", "category", "description")
    list_editable = ("is_active",)

    class TrainingSessionInline(admin.TabularInline):
        model = TrainingSession
        extra = 1
        fields = ("label", "start_date", "application_deadline", "status", "capacity", "is_active")

    inlines = (TrainingSessionInline,)


@admin.register(TrainingSession)
class TrainingSessionAdmin(admin.ModelAdmin):
    list_display = ("program", "label", "start_date", "application_deadline", "status", "capacity", "is_active")
    list_filter = ("status", "is_active", "program")
    search_fields = ("program__title", "label")


@admin.register(ApplicationDocument)
class ApplicationDocumentAdmin(admin.ModelAdmin):
    list_display = ("application", "name", "required", "uploaded_at")
    list_filter = ("required", "uploaded_at")
    search_fields = ("name", "application__user__email")
    readonly_fields = ("uploaded_at",)

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        CandidateNotification.objects.create(
            user=obj.application.user,
            type=CandidateNotification.Type.DOCUMENT,
            title="Document ajouté à votre dossier",
            body=f"Le document « {obj.name} » a été ajouté à votre candidature.",
            link=f"/candidature/{obj.application.pk}/",
        )


@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = ("application", "scheduled_at", "modality", "status")
    list_filter = ("status", "modality", "scheduled_at")
    search_fields = ("application__user__email", "location")
    date_hierarchy = "scheduled_at"

    def save_model(self, request, obj, form, change):
        previous_status = None
        if change:
            previous_status = Interview.objects.get(pk=obj.pk).status
        super().save_model(request, obj, form, change)
        if not change or previous_status != obj.status:
            CandidateNotification.objects.create(
                user=obj.application.user,
                type=CandidateNotification.Type.INTERVIEW,
                title="Convocation ou entretien mis à jour",
                body=f"Entretien prévu le {obj.scheduled_at:%d/%m/%Y à %H:%M}.",
                link="/portail/entretiens/",
            )


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ("subject", "application", "updated_at")
    search_fields = ("subject", "application__user__email")
    filter_horizontal = ("participants",)

    class ConversationMessageInline(admin.TabularInline):
        model = ConversationMessage
        extra = 1
        fields = ("sender", "body", "is_read", "created_at")
        readonly_fields = ("created_at",)

    inlines = (ConversationMessageInline,)


@admin.register(ConversationMessage)
class ConversationMessageAdmin(admin.ModelAdmin):
    list_display = ("conversation", "sender", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("body", "sender__email")
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        for participant in obj.conversation.participants.exclude(pk=obj.sender.pk):
            CandidateNotification.objects.create(
                user=participant,
                type=CandidateNotification.Type.MESSAGE,
                title="Nouvelle réponse dans votre messagerie",
                body=obj.body[:180],
                link=f"/portail/messagerie/{obj.conversation.pk}/",
            )


@admin.register(CandidateNotification)
class CandidateNotificationAdmin(admin.ModelAdmin):
    list_display = ("user", "type", "title", "is_read", "created_at")
    list_filter = ("type", "is_read", "created_at")
    search_fields = ("user__email", "title", "body")
    actions = ("mark_notifications_read",)

    @admin.action(description="Marquer les notifications comme lues")
    def mark_notifications_read(self, request, queryset):
        updated = queryset.filter(is_read=False).update(is_read=True)
        if updated:
            self.message_user(request, f"{updated} notification(s) marquée(s) comme lue(s).", messages.SUCCESS)
