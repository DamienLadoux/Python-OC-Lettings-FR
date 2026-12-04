"""Render the letting list and detail pages."""

from django.shortcuts import get_object_or_404, render

from .models import Letting


def index(request):
    """Render all available lettings.

    Args:
        request: HTTP request received by Django.

    Returns:
        An HTTP response rendered from the letting index template.
    """
    lettings_list = Letting.objects.all()
    context = {'lettings_list': lettings_list}
    return render(request, 'lettings/index.html', context)


def letting(request, letting_id):
    """Render one letting and its address.

    Args:
        request: HTTP request received by Django.
        letting_id: Primary key of the letting to display.

    Returns:
        An HTTP response rendered from the letting detail template.

    Raises:
        Http404: If no letting matches ``letting_id``.
    """
    selected_letting = get_object_or_404(Letting, id=letting_id)
    context = {
        'title': selected_letting.title,
        'address': selected_letting.address,
    }
    return render(request, 'lettings/letting.html', context)
