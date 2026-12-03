"""Views shared by the Orange County Lettings website."""

from django.shortcuts import render


def index(request):
    """Display the site home page."""
    return render(request, 'index.html')


def error_404(request, exception):
    """Render the user-friendly page for an unknown URL."""
    return render(request, '404.html', status=404)


def error_500(request):
    """Render the user-friendly page for an internal server error."""
    return render(request, '500.html', status=500)
