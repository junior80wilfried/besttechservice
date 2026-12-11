from django.conf import settings
from django.db import models
from django.utils import timezone


class TrainingCourse(models.TextChoices):
    CCNA = "ccna", "CCNA"
    CCNP = "ccnp", "CCNP Enterprise"
    DEVNET = "devnet", "DevNet Associate / CCNA Automation"
    CCNA_SECURITY = "ccna-security", "Sécurité réseau (ancien CCNA Security)"
    CYBEROPS = "cyberops", "CyberOps Associate / CCNA Cybersecurity"
    ETHICAL_HACKER = "ethical-hacker", "Cisco Ethical Hacker"
    CYBERSECURITY_FOUNDATIONS = "cybersecurity-foundations", "Cybersecurity Foundations & Enterprise Security"


class ContactRequest(models.Model):
    class Need(models.TextChoices):
        AUDIT = "audit", "Audit de sécurité informatique"
        RESEAUX = "reseaux", "Réseaux et maintenance informatique"
        FORMATION = "formation", "Formations et certifications (BestTech Academy)"
        DEV = "dev", "Développement logiciel"
        MARKETING = "marketing", "Marketing digital"

    Course = TrainingCourse

    class Status(models.TextChoices):
        NEW = "new", "Nouvelle"
        IN_PROGRESS = "in_progress", "En cours"
        DONE = "done", "Traitée"

    name = models.CharField("Nom et fonction", max_length=150)
    company = models.CharField("Entreprise", max_length=150)
    need = models.CharField("Besoin", max_length=20, choices=Need.choices)
    course = models.CharField("Formation demandée", max_length=40, choices=Course.choices, blank=True)
    email = models.EmailField("E-mail", blank=True)
    phone = models.CharField("Téléphone", max_length=30, blank=True)
    status = models.CharField("Statut", max_length=20, choices=Status.choices, default=Status.NEW)
    internal_note = models.TextField("Note interne", blank=True)
    email_sent = models.BooleanField("Notification envoyée", default=False)
    ip_address = models.GenericIPAddressField("Adresse IP", null=True, blank=True)
    user_agent = models.CharField("Navigateur", max_length=255, blank=True)
    created_at = models.DateTimeField("Reçue le", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "demande de contact"
        verbose_name_plural = "demandes de contact"

    def __str__(self):
        return f"{self.name} — {self.company} ({self.get_need_display()})"


class CandidateProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="candidate_profile",
        verbose_name="Utilisateur",
    )
    phone = models.CharField("Téléphone", max_length=30)
    organization = models.CharField("Entreprise ou établissement", max_length=150, blank=True)
    city = models.CharField("Ville", max_length=100, blank=True)
    birth_date = models.DateField("Date de naissance", null=True, blank=True)
    academic_background = models.TextField("Parcours académique", blank=True)
    professional_background = models.TextField("Expérience professionnelle", blank=True)
    address = models.CharField("Adresse", max_length=255, blank=True)
    updated_at = models.DateTimeField("Mise à jour", auto_now=True)

    class Meta:
        verbose_name = "profil candidat"
        verbose_name_plural = "profils candidats"

    def __str__(self):
        return f"Profil candidat — {self.user.get_full_name() or self.user.username}"


class TrainingProgram(models.Model):
    class Level(models.TextChoices):
        BEGINNER = "beginner", "Débutant"
        INTERMEDIATE = "intermediate", "Intermédiaire"
        ADVANCED = "advanced", "Avancé"
        EXECUTIVE = "executive", "Executive"

    class Modality(models.TextChoices):
        IN_PERSON = "in_person", "Présentiel"
        ONLINE = "online", "À distance"
        HYBRID = "hybrid", "Hybride"

    key = models.CharField("Identifiant", max_length=40, choices=TrainingCourse.choices, unique=True)
    title = models.CharField("Titre", max_length=180)
    category = models.CharField("Catégorie", max_length=100)
    description = models.TextField("Description", blank=True)
    level = models.CharField("Niveau", max_length=20, choices=Level.choices, default=Level.INTERMEDIATE)
    modality = models.CharField("Modalité", max_length=20, choices=Modality.choices, default=Modality.HYBRID)
    cover = models.ImageField("Image de couverture", upload_to="formations/couvertures/", blank=True)
    is_active = models.BooleanField("Visible aux candidats", default=True)
    created_at = models.DateTimeField("Créée le", auto_now_add=True)
    updated_at = models.DateTimeField("Mise à jour", auto_now=True)

    class Meta:
        ordering = ["title"]
        verbose_name = "formation"
        verbose_name_plural = "formations"

    def __str__(self):
        return self.title


class TrainingSession(models.Model):
    class Status(models.TextChoices):
        UPCOMING = "upcoming", "À venir"
        OPEN = "open", "Inscriptions ouvertes"
        CLOSED = "closed", "Inscriptions fermées"

    program = models.ForeignKey(
        TrainingProgram,
        on_delete=models.CASCADE,
        related_name="sessions",
        verbose_name="Formation",
    )
    label = models.CharField("Intitulé", max_length=120)
    start_date = models.DateField("Date de rentrée", null=True, blank=True)
    application_deadline = models.DateField("Date limite de candidature", null=True, blank=True)
    status = models.CharField("Statut", max_length=20, choices=Status.choices, default=Status.UPCOMING)
    capacity = models.PositiveIntegerField("Places disponibles", null=True, blank=True)
    is_active = models.BooleanField("Session active", default=True)
    created_at = models.DateTimeField("Créée le", auto_now_add=True)
    updated_at = models.DateTimeField("Mise à jour", auto_now=True)

    class Meta:
        ordering = ["start_date", "application_deadline"]
        verbose_name = "session de formation"
        verbose_name_plural = "sessions de formation"

    def __str__(self):
        return f"{self.program.title} — {self.label}"

    @property
    def closing_badge(self):
        if not self.application_deadline:
            return "À venir" if self.status == self.Status.UPCOMING else "Date à confirmer"
        today = timezone.localdate()
        if self.application_deadline < today or self.status == self.Status.CLOSED:
            return "Inscriptions fermées"
        remaining = (self.application_deadline - today).days
        if remaining == 0:
            return "Clôture aujourd’hui"
        if remaining <= 3:
            return "Clôture dans trois jours"
        if self.status == self.Status.OPEN:
            return "Inscriptions ouvertes"
        return "Inscriptions à venir"


class TrainingApplication(models.Model):
    Course = TrainingCourse

    class Status(models.TextChoices):
        DRAFT = "draft", "Brouillon"
        SUBMITTED = "submitted", "Pré-candidature envoyée"
        IN_REVIEW = "in_review", "Dossier à l'étude"
        DOCUMENTS = "documents", "Documents complémentaires demandés"
        INTERVIEW = "interview", "Entretien ou validation"
        ACCEPTED = "accepted", "Candidature acceptée"
        REJECTED = "rejected", "Candidature non retenue"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="training_applications",
        verbose_name="Candidat",
    )
    course = models.CharField("Formation", max_length=40, choices=Course.choices)
    session = models.ForeignKey(
        TrainingSession,
        on_delete=models.SET_NULL,
        related_name="applications",
        null=True,
        blank=True,
        verbose_name="Session",
    )
    level = models.CharField("Niveau académique ou professionnel", max_length=150)
    motivation = models.TextField("Motivation")
    phone = models.CharField("Téléphone", max_length=30)
    organization = models.CharField("Entreprise ou établissement", max_length=150, blank=True)
    cv = models.FileField("CV", upload_to="candidatures/cv/", blank=True)
    diploma = models.FileField("Diplôme ou justificatif", upload_to="candidatures/diplomes/", blank=True)
    status = models.CharField("Statut", max_length=20, choices=Status.choices, default=Status.DRAFT)
    internal_note = models.TextField("Note interne", blank=True)
    created_at = models.DateTimeField("Déposée le", auto_now_add=True)
    updated_at = models.DateTimeField("Mise à jour", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "candidature"
        verbose_name_plural = "candidatures"

    def __str__(self):
        return f"{self.user.username} — {self.get_course_display()} ({self.get_status_display()})"


class ApplicationDocument(models.Model):
    application = models.ForeignKey(
        TrainingApplication,
        on_delete=models.CASCADE,
        related_name="documents",
        verbose_name="Candidature",
    )
    name = models.CharField("Nom du document", max_length=120)
    file = models.FileField("Fichier", upload_to="candidatures/documents/")
    required = models.BooleanField("Document requis", default=False)
    uploaded_at = models.DateTimeField("Téléversé le", auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]
        verbose_name = "document de candidature"
        verbose_name_plural = "documents de candidature"

    def __str__(self):
        return f"{self.name} — dossier {self.application.pk}"


class Interview(models.Model):
    class Status(models.TextChoices):
        SCHEDULED = "scheduled", "Programmé"
        COMPLETED = "completed", "Terminé"
        CANCELLED = "cancelled", "Annulé"

    class Modality(models.TextChoices):
        IN_PERSON = "in_person", "Présentiel"
        ONLINE = "online", "À distance"
        PHONE = "phone", "Téléphonique"

    application = models.ForeignKey(
        TrainingApplication,
        on_delete=models.CASCADE,
        related_name="interviews",
        verbose_name="Candidature",
    )
    scheduled_at = models.DateTimeField("Date et heure")
    modality = models.CharField("Modalité", max_length=20, choices=Modality.choices, default=Modality.ONLINE)
    location = models.CharField("Lieu ou lien", max_length=255, blank=True)
    status = models.CharField("Statut", max_length=20, choices=Status.choices, default=Status.SCHEDULED)
    notes = models.TextField("Informations de convocation", blank=True)
    created_at = models.DateTimeField("Créée le", auto_now_add=True)

    class Meta:
        ordering = ["scheduled_at"]
        verbose_name = "entretien"
        verbose_name_plural = "entretiens"

    def __str__(self):
        return f"Entretien dossier {self.application.pk} — {self.scheduled_at:%d/%m/%Y %H:%M}"


class Conversation(models.Model):
    participants = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="conversations",
        verbose_name="Participants",
    )
    subject = models.CharField("Objet", max_length=180)
    application = models.ForeignKey(
        TrainingApplication,
        on_delete=models.SET_NULL,
        related_name="conversations",
        null=True,
        blank=True,
        verbose_name="Candidature",
    )
    created_at = models.DateTimeField("Créée le", auto_now_add=True)
    updated_at = models.DateTimeField("Mise à jour", auto_now=True)

    class Meta:
        ordering = ["-updated_at"]
        verbose_name = "conversation"
        verbose_name_plural = "conversations"

    def __str__(self):
        return self.subject


class ConversationMessage(models.Model):
    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name="messages",
        verbose_name="Conversation",
    )
    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="sent_conversation_messages",
        verbose_name="Expéditeur",
    )
    body = models.TextField("Message")
    is_read = models.BooleanField("Lu", default=False)
    created_at = models.DateTimeField("Envoyé le", auto_now_add=True)

    class Meta:
        ordering = ["created_at"]
        verbose_name = "message"
        verbose_name_plural = "messages"

    def __str__(self):
        return f"{self.sender.username} — {self.created_at:%d/%m/%Y %H:%M}"


class CandidateNotification(models.Model):
    class Type(models.TextChoices):
        APPLICATION = "application", "Candidature"
        STATUS = "status", "Changement de statut"
        DOCUMENT = "document", "Documents"
        INTERVIEW = "interview", "Entretien"
        MESSAGE = "message", "Message"
        REMINDER = "reminder", "Rappel"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="candidate_notifications",
        verbose_name="Utilisateur",
    )
    type = models.CharField("Type", max_length=20, choices=Type.choices)
    title = models.CharField("Titre", max_length=180)
    body = models.TextField("Description", blank=True)
    link = models.CharField("Lien", max_length=255, blank=True)
    is_read = models.BooleanField("Lu", default=False)
    created_at = models.DateTimeField("Créée le", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "notification candidat"
        verbose_name_plural = "notifications candidats"
