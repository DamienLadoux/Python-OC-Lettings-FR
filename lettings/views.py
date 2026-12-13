"""Render the letting list and detail pages."""

import logging

from django.http import Http404
from django.shortcuts import get_object_or_404, render

from .models import Letting

logger = logging.getLogger(__name__)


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
    try:
        selected_letting = get_object_or_404(Letting, id=letting_id)
    except Http404:
        logger.warning('Letting not found.', extra={'letting_id': letting_id})
        raise
    context = {
        'title': selected_letting.title,
        'address': selected_letting.address,
    }
    return render(request, 'lettings/letting.html', context)
