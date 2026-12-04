"""Define the database model for user profiles."""

from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    """Store additional information associated with a Django user.

    Attributes:
        user: Unique Django user associated with the profile.
        favorite_city: Optional city selected by the user.
    """

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    favorite_city = models.CharField(max_length=64, blank=True)

    def __str__(self):
        """Return the associated username."""
        return self.user.username
