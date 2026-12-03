"""Register the profile model in the Django administration."""

from django.contrib import admin

from .models import Profile


admin.site.register(Profile)
