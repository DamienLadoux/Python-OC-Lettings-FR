"""Register letting models in the Django administration."""

from django.contrib import admin

from .models import Address, Letting


admin.site.register(Address)
admin.site.register(Letting)
