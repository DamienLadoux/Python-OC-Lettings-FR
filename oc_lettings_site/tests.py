"""Test project-level pages and error handlers."""

import logging

from django.test import TestCase, override_settings
from django.urls import path, reverse

from .settings import RedactHttpQueryFilter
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
        """Render and log the custom 404 page without request contents."""
        with self.assertLogs('oc_lettings_site.views', level='WARNING') as logs:
            response = self.client.get('/unknown-page/')

        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, '404.html')
        self.assertContains(response, 'Page not found', status_code=404)
        record = logs.records[0]
        self.assertEqual(record.getMessage(), 'Page not found.')
        self.assertEqual(record.__dict__['http.response.status_code'], 404)
        self.assertEqual(record.__dict__['http.request.method'], 'GET')
        self.assertIsNone(record.__dict__['http.route'])

    @override_settings(DEBUG=False)
    def test_routed_404_logs_the_route_pattern(self):
        """Log the safe route pattern when a view returns a 404 response."""
        with self.assertLogs('oc_lettings_site.views', level='WARNING') as logs:
            response = self.client.get('/lettings/999999/')

        self.assertEqual(response.status_code, 404)
        self.assertEqual(
            logs.records[0].__dict__['http.route'],
            'lettings/<int:letting_id>/',
        )

    @override_settings(DEBUG=False, ROOT_URLCONF='oc_lettings_site.tests')
    def test_server_error_uses_custom_500_page(self):
        """Render the custom 500 page after an exception during a request."""
        self.client.raise_request_exception = False

        response = self.client.get('/server-error/')

        self.assertEqual(response.status_code, 500)
        self.assertTemplateUsed(response, '500.html')
        self.assertContains(response, 'Internal server error', status_code=500)


class LoggingPrivacyTests(TestCase):
    """Ensure request query-string values are not retained in log records."""

    def test_http_query_values_are_redacted(self):
        """Remove names and tokens from an automatically formatted request."""
        record = logging.LogRecord(
            name='django.request',
            level=logging.ERROR,
            pathname=__file__,
            lineno=1,
            msg='GET /?name=Alice&token=fake-token HTTP/1.1',
            args=(),
            exc_info=None,
        )

        RedactHttpQueryFilter().filter(record)

        self.assertNotIn('Alice', record.getMessage())
        self.assertNotIn('fake-token', record.getMessage())
        self.assertIn('?[REDACTED]', record.getMessage())
