"""Test project-level pages and error handlers."""

from django.test import TestCase, override_settings
from django.urls import path, reverse

from .urls import urlpatterns as project_urlpatterns
from .views import error_500


def raise_server_error(request):
    """Raise a controlled exception for the 500 integration test.

    Args:
        request: HTTP request sent by the Django test client.

    Raises:
        RuntimeError: Always, to exercise the custom server-error handler.
    """
    raise RuntimeError('Controlled server error for testing')


urlpatterns = [
    path('server-error/', raise_server_error),
] + project_urlpatterns
handler500 = error_500


class SiteViewTests(TestCase):
    """Verify the home page and project-level error pages."""

    def test_home_page(self):
        """Render the public home page through its named URL."""
        url = reverse('index')

        response = self.client.get(url)

        self.assertEqual(url, '/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'index.html')

    @override_settings(DEBUG=False)
    def test_unknown_url_uses_custom_404_page(self):
        """Render the custom 404 template for an unknown URL."""
        response = self.client.get('/unknown-page/')

        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, '404.html')
        self.assertContains(response, 'Page not found', status_code=404)

    @override_settings(DEBUG=False, ROOT_URLCONF='oc_lettings_site.tests')
    def test_server_error_uses_custom_500_page(self):
        """Render the custom 500 page after an exception during a request."""
        self.client.raise_request_exception = False

        response = self.client.get('/server-error/')

        self.assertEqual(response.status_code, 500)
        self.assertTemplateUsed(response, '500.html')
        self.assertContains(response, 'Internal server error', status_code=500)
