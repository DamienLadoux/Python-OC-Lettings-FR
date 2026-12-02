from django.shortcuts import render


def index(request):
    """Display the site home page."""
    return render(request, 'index.html')
