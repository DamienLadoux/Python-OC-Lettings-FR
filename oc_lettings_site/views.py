"""Render pages shared by the Orange County Lettings website."""

import logging

from django.shortcuts import render


logger = logging.getLogger(__name__)


def index(request):
    """Render the site home page.

    Args:
        request: HTTP request received by Django.

    Returns:
        An HTTP response rendered from the home-page template.
    """
    return render(request, 'index.html')


def error_404(request, exception):
    """Render the user-friendly page for an unknown URL.

    Args:
        request: HTTP request that could not be routed.
        exception: Resolver exception that caused the not-found response.

    Returns:
        An HTTP response with the custom page and a 404 status.
    """
    resolver_match = request.resolver_match
    logger.warning(
        'Page not found.',
        extra={
            'http.response.status_code': 404,
            'http.request.method': request.method,
            'http.route': resolver_match.route if resolver_match else None,
        },
    )
    return render(request, '404.html', status=404)


def error_500(request):
    """Render the user-friendly page for an internal server error.

    Args:
        request: HTTP request being processed when the error occurred.

    Returns:
        An HTTP response with the custom page and a 500 status.
    """
    return render(request, '500.html', status=500)
