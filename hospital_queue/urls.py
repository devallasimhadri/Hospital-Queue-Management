from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

# Simple home page
def home(request):
    return render(request, "home.html")

urlpatterns = [
    path("", home, name="home"),  # Homepage
    path("admin/", admin.site.urls),

    # Accounts app
    path("accounts/", include("accounts.urls")),

    # Appointments app
    path("appointments/", include("appointments.urls")),

    # API auth (DRF login/logout UI)
    path("api-auth/", include("rest_framework.urls")),
]
