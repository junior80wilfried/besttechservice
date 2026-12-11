import re

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import validate_email

from .models import ContactRequest, CandidateProfile, TrainingApplication, TrainingSession

PHONE_RE = re.compile(r"^\+?[0-9 .()\-]{6,25}$")


class ContactForm(forms.Form):
    name = forms.CharField(max_length=150, error_messages={"required": "Indiquez votre nom et fonction."})
    company = forms.CharField(max_length=150, error_messages={"required": "Indiquez votre entreprise."})
    need = forms.ChoiceField(
        choices=ContactRequest.Need.choices,
        error_messages={"required": "Choisissez un besoin.", "invalid_choice": "Besoin non reconnu."},
    )
    email = forms.EmailField(required=False, max_length=254, error_messages={"invalid": "Adresse e-mail invalide."})
    phone = forms.CharField(required=False, max_length=30)
    contact = forms.CharField(required=False, max_length=254)  # ancien champ unique « e-mail ou téléphone »
    course = forms.CharField(required=False, max_length=40)

    def clean_phone(self):
        value = self.cleaned_data.get("phone", "").strip()
        if value and not PHONE_RE.fullmatch(value):
            raise ValidationError("Numéro de téléphone invalide.")
        return value

    def clean_course(self):
        value = self.cleaned_data.get("course", "").strip()
        return value if value in ContactRequest.Course.values else ""

    def clean(self):
        data = super().clean()
        legacy = data.get("contact", "").strip()
        if legacy and not data.get("email") and not data.get("phone"):
            if "@" in legacy:
                try:
                    validate_email(legacy)
                    data["email"] = legacy
                except ValidationError:
                    self.add_error("contact", "Adresse e-mail invalide.")
            elif PHONE_RE.fullmatch(legacy):
                data["phone"] = legacy
            else:
                self.add_error("contact", "Indiquez un e-mail ou un numéro de téléphone valide.")
        if not self.errors and not data.get("email") and not data.get("phone"):
            self.add_error("email", "Indiquez au moins un e-mail ou un numéro de téléphone.")
        return data


class RegistrationForm(UserCreationForm):
    first_name = forms.CharField(label="Prénom", max_length=150)
    last_name = forms.CharField(label="Nom", max_length=150)
    email = forms.EmailField(label="Adresse e-mail")
    phone = forms.CharField(label="Téléphone", max_length=30)
    organization = forms.CharField(label="Entreprise ou établissement", max_length=150, required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("first_name", "last_name", "email", "phone", "organization", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("Un compte utilise déjà cette adresse e-mail.")
        return email

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not PHONE_RE.fullmatch(phone):
            raise ValidationError("Numéro de téléphone invalide.")
        return phone

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data["first_name"].strip()
        user.last_name = self.cleaned_data["last_name"].strip()
        user.email = self.cleaned_data["email"]
        user.username = self.cleaned_data["email"]
        if commit:
            user.save()
            CandidateProfile.objects.create(
                user=user,
                phone=self.cleaned_data["phone"],
                organization=self.cleaned_data.get("organization", "").strip(),
            )
        return user


class CandidateProfileForm(forms.ModelForm):
    first_name = forms.CharField(label="Prénom", max_length=150)
    last_name = forms.CharField(label="Nom", max_length=150)
    email = forms.EmailField(label="Adresse e-mail")

    class Meta:
        model = CandidateProfile
        fields = ("phone", "organization", "city", "birth_date", "address", "academic_background", "professional_background")
        labels = {
            "phone": "Téléphone",
            "organization": "Entreprise ou établissement",
            "city": "Ville",
            "birth_date": "Date de naissance",
            "address": "Adresse",
            "academic_background": "Parcours académique",
            "professional_background": "Expérience professionnelle",
        }
        widgets = {
            "birth_date": forms.DateInput(attrs={"type": "date"}),
            "academic_background": forms.Textarea(attrs={"rows": 4}),
            "professional_background": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user")
        super().__init__(*args, **kwargs)
        self.fields["first_name"].initial = user.first_name
        self.fields["last_name"].initial = user.last_name
        self.fields["email"].initial = user.email


class TrainingApplicationForm(forms.ModelForm):
    class Meta:
        model = TrainingApplication
        fields = ("course", "session", "level", "motivation", "phone", "organization", "cv", "diploma")
        labels = {
            "course": "Formation souhaitée",
            "session": "Session",
            "level": "Niveau académique ou professionnel",
            "motivation": "Motivation et objectif",
            "phone": "Téléphone",
            "organization": "Entreprise ou établissement",
            "cv": "CV",
            "diploma": "Diplôme ou justificatif",
        }
        widgets = {
            "course": forms.Select(attrs={"required": True}),
            "session": forms.Select(),
            "level": forms.TextInput(attrs={"placeholder": "Ex. Licence, technicien réseau, professionnel IT"}),
            "motivation": forms.Textarea(attrs={"rows": 6, "placeholder": "Expliquez votre objectif et vos attentes."}),
            "phone": forms.TextInput(attrs={"autocomplete": "tel"}),
            "organization": forms.TextInput(attrs={"autocomplete": "organization"}),
            "cv": forms.ClearableFileInput(),
            "diploma": forms.ClearableFileInput(),
        }

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not PHONE_RE.fullmatch(phone):
            raise ValidationError("Numéro de téléphone invalide.")
        return phone

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        course = None
        if self.is_bound:
            course = self.data.get("course")
        elif self.initial:
            course = self.initial.get("course")
        sessions = TrainingSession.objects.filter(is_active=True)
        if course:
            sessions = sessions.filter(program__key=course)
        self.fields["session"].queryset = sessions

    def clean(self):
        data = super().clean()
        course = data.get("course")
        session = data.get("session")
        if session and course and session.program.key != course:
            self.add_error("session", "Cette session ne correspond pas à la formation choisie.")
        return data

    def clean_cv(self):
        return self._clean_upload("cv")

    def clean_diploma(self):
        return self._clean_upload("diploma")

    def _clean_upload(self, field_name):
        upload = self.cleaned_data.get(field_name)
        if not upload:
            return upload
        allowed_extensions = {".pdf", ".jpg", ".jpeg", ".png", ".doc", ".docx"}
        extension = "." + upload.name.rsplit(".", 1)[-1].lower() if "." in upload.name else ""
        if extension not in allowed_extensions:
            raise ValidationError("Format autorisé : PDF, JPG, PNG, DOC ou DOCX.")
        if upload.size > 5 * 1024 * 1024:
            raise ValidationError("Chaque fichier doit peser au maximum 5 Mo.")
        return upload
