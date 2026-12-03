"""Views for listing profiles and displaying their details."""

from django.shortcuts import get_object_or_404, render

from .models import Profile


def index(request):
    """Display all user profiles."""
    profiles_list = Profile.objects.all()
    context = {'profiles_list': profiles_list}
    return render(request, 'profiles/index.html', context)


def profile(request, username):
    """Display the profile associated with a username."""
    selected_profile = get_object_or_404(Profile, user__username=username)
    context = {'profile': selected_profile}
    return render(request, 'profiles/profile.html', context)
