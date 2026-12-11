import logging

from django.conf import settings
from django.core.mail import EmailMessage
from django.urls import reverse

logger = logging.getLogger(__name__)


def _admin_link(req):
    base = settings.BACKEND_URL.rstrip("/")
    if not base:
        return ""
    return base + reverse("admin:contact_contactrequest_change", args=[req.pk])


def send_notification(req):
    """Prévient l'équipe d'une nouvelle demande. Retourne True si le mail est parti."""
    if not settings.CONTACT_RECIPIENTS:
        logger.warning("CONTACT_RECIPIENTS est vide : notification non envoyée.")
        return False
    lines = [
        f"Nom et fonction : {req.name}",
        f"Entreprise : {req.company}",
        f"Besoin : {req.get_need_display()}",
    ]
    if req.course:
        lines.append(f"Formation : {req.get_course_display()}")
    lines += [f"E-mail : {req.email or '—'}", f"Téléphone : {req.phone or '—'}"]
    link = _admin_link(req)
    if link:
        lines += ["", f"Ouvrir dans l'administration : {link}"]
    EmailMessage(
        subject=f"[BestTech IT] Nouvelle demande — {req.get_need_display()}",
        body="\n".join(lines),
        to=settings.CONTACT_RECIPIENTS,
        reply_to=[req.email] if req.email else None,
    ).send(fail_silently=False)
    return True


def send_autoreply(req):
    """Accusé de réception au visiteur. Le texte est fixe : aucune donnée saisie n'y figure."""
    if not (settings.CONTACT_AUTOREPLY and req.email):
        return False
    body = (
        "Bonjour,\n\n"
        "Nous avons bien reçu votre demande et nous vous répondrons sous 24 h.\n\n"
        f"Une question urgente ? Appelez-nous ou écrivez-nous sur WhatsApp : {settings.CONTACT_PUBLIC_PHONE}.\n\n"
        "BestTech IT\nInnovation · Expertise · Excellence"
    )
    EmailMessage(
        subject="BestTech IT — votre demande a bien été reçue",
        body=body,
        to=[req.email],
        reply_to=settings.CONTACT_RECIPIENTS or None,
    ).send(fail_silently=False)
    return True
