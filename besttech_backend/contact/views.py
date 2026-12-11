import ipaddress
import json
import logging

from django.conf import settings
from django.core.cache import cache
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from .emails import send_autoreply, send_notification
from .forms import CandidateProfileForm, ContactForm, RegistrationForm, TrainingApplicationForm
from .models import (
    ApplicationDocument,
    CandidateNotification,
    CandidateProfile,
    Conversation,
    ConversationMessage,
    ContactRequest,
    Interview,
    TrainingApplication,
    TrainingProgram,
    TrainingSession,
)

logger = logging.getLogger(__name__)
OK_MESSAGE = "Merci, votre demande a été envoyée. Nous vous répondrons sous 24 h."


def client_ip(request):
    ip = request.META.get("REMOTE_ADDR")
    if settings.TRUST_X_FORWARDED_FOR:
        forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "")
        if forwarded:
            ip = forwarded.split(",")[-1].strip()  # dernière entrée = celle ajoutée par notre proxy
    try:
        return str(ipaddress.ip_address(ip))
    except (ValueError, TypeError):
        return None


def origin_allowed(request):
    origin = request.headers.get("Origin")
    if not origin:
        return True
    same_site = f"{request.scheme}://{request.get_host()}"
    return origin == same_site or origin in settings.CORS_ALLOWED_ORIGINS


def rate_limited(ip):
    key = f"contact-rl:{ip}"
    cache.add(key, 0, settings.CONTACT_RATE_WINDOW)
    try:
        count = cache.incr(key)
    except ValueError:
        cache.set(key, 1, settings.CONTACT_RATE_WINDOW)
        count = 1
    return count > settings.CONTACT_RATE_LIMIT


def payload(request):
    if request.content_type == "application/json":
        try:
            data = json.loads(request.body or b"{}")
        except ValueError:
            return {}
        if not isinstance(data, dict):
            return {}
        return {k: str(v) for k, v in data.items() if isinstance(v, (str, int, float))}
    return request.POST


@csrf_exempt
@require_POST
def contact_create(request):
    if not origin_allowed(request):
        return JsonResponse({"ok": False, "error": "Origine non autorisée."}, status=403)
    ip = client_ip(request)
    if rate_limited(ip or "inconnue"):
        return JsonResponse(
            {"ok": False, "error": "Trop de demandes. Réessayez dans quelques minutes ou écrivez-nous sur WhatsApp."},
            status=429,
        )
    data = payload(request)
    if data.get("_gotcha"):  # champ piège rempli = robot : on répond « ok » sans rien enregistrer
        return JsonResponse({"ok": True, "message": OK_MESSAGE}, status=201)

    form = ContactForm(data)
    if not form.is_valid():
        errors = {field: [str(e) for e in errs] for field, errs in form.errors.items()}
        return JsonResponse({"ok": False, "errors": errors}, status=400)

    cd = form.cleaned_data
    obj = ContactRequest.objects.create(
        name=cd["name"], company=cd["company"], need=cd["need"], course=cd["course"],
        email=cd["email"], phone=cd["phone"], ip_address=ip,
        user_agent=request.headers.get("User-Agent", "")[:255],
    )
    # La demande est déjà enregistrée : une panne d'e-mail ne doit jamais la faire perdre.
    try:
        if send_notification(obj):
            obj.email_sent = True
            obj.save(update_fields=["email_sent"])
    except Exception:
        logger.exception("Échec de la notification e-mail pour la demande #%s", obj.pk)
    try:
        send_autoreply(obj)
    except Exception:
        logger.exception("Échec de l'accusé de réception pour la demande #%s", obj.pk)
    return JsonResponse({"ok": True, "message": OK_MESSAGE}, status=201)


@require_GET
def health(request):
    return JsonResponse({"status": "ok"})


def register(request):
    if request.user.is_authenticated:
        return redirect("tableau-de-bord")
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("tableau-de-bord")
    else:
        form = RegistrationForm()
    return render(request, "contact/register.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("tableau-de-bord")
    error = ""
    if request.method == "POST":
        identifier = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=identifier, password=password)
        if user is not None:
            login(request, user)
            next_url = request.POST.get("next") or request.GET.get("next")
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)
            return redirect("tableau-de-bord")
        error = "Identifiant ou mot de passe incorrect."
    return render(request, "contact/login.html", {
        "error": error,
        "next": request.POST.get("next") or request.GET.get("next", ""),
    })


@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("home")
    return render(request, "contact/logout_confirm.html")


@login_required
def dashboard(request):
    applications = TrainingApplication.objects.filter(user=request.user)
    profile = getattr(request.user, "candidate_profile", None)
    status_counts = {
        "submitted": applications.filter(status=TrainingApplication.Status.SUBMITTED).count(),
        "active": applications.exclude(status__in=[
            TrainingApplication.Status.ACCEPTED,
            TrainingApplication.Status.REJECTED,
        ]).count(),
        "accepted": applications.filter(status=TrainingApplication.Status.ACCEPTED).count(),
    }
    latest_application = applications.first()
    today = timezone.localdate()
    programs = TrainingProgram.objects.filter(is_active=True).prefetch_related("sessions").order_by("title")[:6]
    open_sessions = TrainingSession.objects.filter(
        is_active=True,
        program__is_active=True,
    ).select_related("program").order_by("application_deadline", "start_date")
    return render(request, "contact/dashboard.html", {
        "applications": applications,
        "profile": profile,
        "status_counts": status_counts,
        "latest_application": latest_application,
        "programs": programs,
        "open_sessions": open_sessions,
        "today": today,
    })


@login_required
def formations(request):
    programs = TrainingProgram.objects.filter(is_active=True).prefetch_related("sessions")
    query = request.GET.get("q", "").strip()
    category = request.GET.get("categorie", "").strip()
    level = request.GET.get("niveau", "").strip()
    modality = request.GET.get("modalite", "").strip()
    if query:
        programs = programs.filter(title__icontains=query)
    if category:
        programs = programs.filter(category__iexact=category)
    if level:
        programs = programs.filter(level=level)
    if modality:
        programs = programs.filter(modality=modality)
    categories = TrainingProgram.objects.filter(is_active=True).values_list("category", flat=True).distinct()
    return render(request, "contact/portal_formations.html", {
        "programs": programs,
        "categories": categories,
        "levels": TrainingProgram.Level.choices,
        "modalities": TrainingProgram.Modality.choices,
    })


@login_required
def candidatures(request):
    applications = TrainingApplication.objects.filter(user=request.user)
    status_filter = request.GET.get("statut", "").strip()
    if status_filter:
        applications = applications.filter(status=status_filter)
    return render(request, "contact/portal_applications.html", {
        "applications": applications,
        "statuses": TrainingApplication.Status.choices,
    })


@login_required
def entretiens(request):
    interviews = Interview.objects.filter(application__user=request.user).select_related("application")
    return render(request, "contact/portal_interviews.html", {"interviews": interviews})


@login_required
def messagerie(request, conversation_id=None):
    conversations = Conversation.objects.filter(participants=request.user).distinct()
    conversation = None
    if conversation_id:
        conversation = get_object_or_404(Conversation, pk=conversation_id, participants=request.user)
    elif conversations.exists():
        conversation = conversations.first()
    if request.method == "POST" and conversation:
        body = request.POST.get("body", "").strip()
        if body:
            message = ConversationMessage.objects.create(
                conversation=conversation,
                sender=request.user,
                body=body,
            )
            conversation.updated_at = message.created_at
            conversation.save(update_fields=["updated_at"])
            CandidateNotification.objects.filter(
                user=request.user,
                type=CandidateNotification.Type.MESSAGE,
            ).update(is_read=True)
            return redirect("messagerie-detail", conversation_id=conversation.pk)
    if conversation:
        ConversationMessage.objects.filter(conversation=conversation).exclude(sender=request.user).update(is_read=True)
    return render(request, "contact/portal_messaging.html", {
        "conversations": conversations,
        "conversation": conversation,
    })


@login_required
def notifications(request):
    items = CandidateNotification.objects.filter(user=request.user)
    if request.method == "POST":
        items.update(is_read=True)
        return redirect("notifications")
    return render(request, "contact/portal_notifications.html", {"notifications": items})


@login_required
def application_create(request):
    initial = {}
    profile = getattr(request.user, "candidate_profile", None)
    if profile:
        initial["phone"] = profile.phone
        initial["organization"] = profile.organization
    course = request.GET.get("cours")
    if course:
        initial["course"] = course
    session_id = request.GET.get("session")
    if session_id:
        initial["session"] = session_id

    if request.method == "POST":
        form = TrainingApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.status = (
                TrainingApplication.Status.DRAFT
                if request.POST.get("action") == "draft"
                else TrainingApplication.Status.SUBMITTED
            )
            application.save()
            if application.status == TrainingApplication.Status.SUBMITTED:
                CandidateNotification.objects.create(
                    user=request.user,
                    type=CandidateNotification.Type.APPLICATION,
                    title="Candidature confirmée",
                    body=f"Votre dossier pour {application.get_course_display()} a bien été reçu.",
                    link=f"/candidature/{application.pk}/",
                )
            if profile:
                profile.phone = application.phone
                profile.organization = application.organization
                profile.save(update_fields=["phone", "organization", "updated_at"])
            return redirect("candidature-detail", pk=application.pk)
    else:
        form = TrainingApplicationForm(initial=initial)
    return render(request, "contact/application_form.html", {"form": form})


@login_required
def application_detail(request, pk):
    application = get_object_or_404(TrainingApplication, pk=pk, user=request.user)
    return render(request, "contact/application_detail.html", {"application": application})


@login_required
def application_edit(request, pk):
    application = get_object_or_404(TrainingApplication, pk=pk, user=request.user)
    if application.status != TrainingApplication.Status.DRAFT:
        return redirect("candidature-detail", pk=application.pk)
    if request.method == "POST":
        form = TrainingApplicationForm(request.POST, request.FILES, instance=application)
        if form.is_valid():
            application = form.save(commit=False)
            application.status = (
                TrainingApplication.Status.DRAFT
                if request.POST.get("action") == "draft"
                else TrainingApplication.Status.SUBMITTED
            )
            application.save()
            if application.status == TrainingApplication.Status.SUBMITTED:
                CandidateNotification.objects.create(
                    user=request.user,
                    type=CandidateNotification.Type.APPLICATION,
                    title="Candidature confirmée",
                    body=f"Votre dossier pour {application.get_course_display()} a bien été reçu.",
                    link=f"/candidature/{application.pk}/",
                )
            return redirect("candidature-detail", pk=application.pk)
    else:
        form = TrainingApplicationForm(instance=application)
    return render(request, "contact/application_form.html", {"form": form, "application": application})


@login_required
def profile_edit(request):
    profile, _ = CandidateProfile.objects.get_or_create(
        user=request.user,
        defaults={"phone": ""},
    )
    if request.method == "POST":
        form = CandidateProfileForm(request.POST, instance=profile, user=request.user)
        if form.is_valid():
            profile = form.save()
            request.user.first_name = form.cleaned_data["first_name"].strip()
            request.user.last_name = form.cleaned_data["last_name"].strip()
            request.user.email = form.cleaned_data["email"].strip().lower()
            request.user.save(update_fields=["first_name", "last_name", "email"])
            return redirect("profil-candidat")
    else:
        form = CandidateProfileForm(instance=profile, user=request.user)
    return render(request, "contact/portal_profile.html", {"form": form})


@staff_member_required
def admin_dashboard(request):
    applications = TrainingApplication.objects.select_related("user", "session", "session__program")
    contacts = ContactRequest.objects.all()
    today = timezone.localdate()
    context = {
        "application_count": applications.count(),
        "submitted_count": applications.filter(status=TrainingApplication.Status.SUBMITTED).count(),
        "active_count": applications.exclude(status__in=[
            TrainingApplication.Status.ACCEPTED,
            TrainingApplication.Status.REJECTED,
        ]).count(),
        "accepted_count": applications.filter(status=TrainingApplication.Status.ACCEPTED).count(),
        "contact_count": contacts.count(),
        "new_contact_count": contacts.filter(status=ContactRequest.Status.NEW).count(),
        "program_count": TrainingProgram.objects.filter(is_active=True).count(),
        "interview_count": Interview.objects.filter(status=Interview.Status.SCHEDULED).count(),
        "recent_applications": applications.order_by("-updated_at")[:8],
        "recent_contacts": contacts[:8],
        "upcoming_interviews": Interview.objects.filter(
            status=Interview.Status.SCHEDULED,
            scheduled_at__date__gte=today,
        ).select_related("application", "application__user").order_by("scheduled_at")[:6],
    }
    return render(request, "contact/admin_dashboard.html", context)


@staff_member_required
def admin_applications(request):
    applications = TrainingApplication.objects.select_related("user", "session", "session__program")
    status = request.GET.get("statut", "").strip()
    query = request.GET.get("q", "").strip()
    if status:
        applications = applications.filter(status=status)
    if query:
        applications = applications.filter(
            user__first_name__icontains=query
        ) | applications.filter(
            user__last_name__icontains=query
        ) | applications.filter(
            user__email__icontains=query
        ) | applications.filter(
            phone__icontains=query
        )
    return render(request, "contact/admin_applications.html", {
        "applications": applications.order_by("-updated_at"),
        "statuses": TrainingApplication.Status.choices,
        "selected_status": status,
        "query": query,
    })


@staff_member_required
def admin_application_detail(request, pk):
    application = get_object_or_404(
        TrainingApplication.objects.select_related("user", "session", "session__program"),
        pk=pk,
    )
    if request.method == "POST":
        status = request.POST.get("status", "").strip()
        note = request.POST.get("internal_note", "").strip()
        if status in TrainingApplication.Status.values:
            previous_status = application.status
            application.status = status
            application.internal_note = note
            application.save(update_fields=["status", "internal_note", "updated_at"])
            if previous_status != status:
                CandidateNotification.objects.create(
                    user=application.user,
                    type=CandidateNotification.Type.STATUS,
                    title="Statut de candidature mis à jour",
                    body=f"Votre dossier est maintenant « {application.get_status_display()} ».",
                    link=f"/candidature/{application.pk}/",
                )
            return redirect("admin-candidature-detail", pk=application.pk)
    return render(request, "contact/admin_application_detail.html", {
        "application": application,
        "statuses": TrainingApplication.Status.choices,
        "documents": application.documents.select_related("application").all(),
        "interviews": application.interviews.all(),
    })


@staff_member_required
def admin_contacts(request):
    contacts = ContactRequest.objects.all()
    status = request.GET.get("statut", "").strip()
    if status:
        contacts = contacts.filter(status=status)
    return render(request, "contact/admin_contacts.html", {
        "contacts": contacts,
        "statuses": ContactRequest.Status.choices,
        "selected_status": status,
    })


@staff_member_required
def admin_catalog(request):
    programs = TrainingProgram.objects.prefetch_related("sessions").all()
    sessions = TrainingSession.objects.select_related("program").all()
    return render(request, "contact/admin_catalog.html", {
        "programs": programs,
        "sessions": sessions,
    })


@staff_member_required
def admin_interviews(request):
    status = request.GET.get("statut", "").strip()
    interviews = Interview.objects.select_related("application", "application__user")
    if status:
        interviews = interviews.filter(status=status)
    return render(request, "contact/admin_interviews.html", {
        "interviews": interviews.order_by("scheduled_at"),
        "statuses": Interview.Status.choices,
        "selected_status": status,
    })
