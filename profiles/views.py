"""Render the profile list and detail pages."""

from django.shortcuts import get_object_or_404, render

from .models import Profile


def index(request):
    """Render all user profiles.

    Args:
        request: HTTP request received by Django.

    Returns:
        An HTTP response rendered from the profile index template.
    """
    profiles_list = Profile.objects.all()
    context = {'profiles_list': profiles_list}
    return render(request, 'profiles/index.html', context)


def profile(request, username):
    """Render the profile associated with a username.

    Args:
        request: HTTP request received by Django.
        username: Username whose profile must be displayed.

    Returns:
        An HTTP response rendered from the profile detail template.

    Raises:
        Http404: If no profile belongs to ``username``.
    """
    selected_profile = get_object_or_404(Profile, user__username=username)
    context = {'profile': selected_profile}
    return render(request, 'profiles/profile.html', context)
