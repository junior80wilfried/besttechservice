from django.urls import path

from . import views

urlpatterns = [
    path("contact/", views.contact_create, name="contact-create"),
    path("health/", views.health, name="health"),
]
