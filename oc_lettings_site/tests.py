"""Tests for project-level pages and error handlers."""

from django.test import RequestFactory, TestCase, override_settings
from django.urls import reverse

from .views import error_500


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

    def test_server_error_handler_uses_custom_500_page(self):
        """Render the custom 500 template with the expected status."""
        request = RequestFactory().get('/server-error/')

        response = error_500(request)

        self.assertEqual(response.status_code, 500)
        self.assertIn(b'Internal server error', response.content)
