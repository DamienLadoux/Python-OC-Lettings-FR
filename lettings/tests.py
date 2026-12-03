"""Tests for the lettings models, URLs, views, and administration."""

from django.contrib import admin
from django.test import TestCase
from django.urls import reverse

from .models import Address, Letting


class LettingModelTests(TestCase):
    """Verify the models moved to the lettings application."""

    def setUp(self):
        """Create a letting and its address for each test."""
        self.address = Address.objects.create(
            number=10,
            street='Main Street',
            city='Orange',
            state='CA',
            zip_code=92866,
            country_iso_code='USA',
        )
        self.letting = Letting.objects.create(
            title='Test letting',
            address=self.address,
        )

    def test_string_representations(self):
        """Return readable labels for addresses and lettings."""
        self.assertEqual(str(self.address), '10 Main Street')
        self.assertEqual(str(self.letting), 'Test letting')

    def test_address_plural_name(self):
        """Use the correct English plural in the administration."""
        self.assertEqual(Address._meta.verbose_name_plural, 'addresses')

    def test_models_are_registered_in_admin(self):
        """Expose the moved models in the Django administration."""
        self.assertIn(Address, admin.site._registry)
        self.assertIn(Letting, admin.site._registry)


class LettingViewTests(TestCase):
    """Verify the namespaced letting routes and their pages."""

    def setUp(self):
        """Create a letting displayed by the list and detail pages."""
        address = Address.objects.create(
            number=20,
            street='Market Street',
            city='Irvine',
            state='CA',
            zip_code=92602,
            country_iso_code='USA',
        )
        self.letting = Letting.objects.create(
            title='Irvine home',
            address=address,
        )

    def test_index_route_and_template(self):
        """List lettings through the application namespace."""
        url = reverse('lettings:index')

        response = self.client.get(url)

        self.assertEqual(url, '/lettings/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'lettings/index.html')
        self.assertContains(response, self.letting.title)

    def test_detail_route_and_template(self):
        """Display a letting through the application namespace."""
        url = reverse('lettings:letting', args=[self.letting.id])

        response = self.client.get(url)

        self.assertEqual(url, f'/lettings/{self.letting.id}/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'lettings/letting.html')
        self.assertContains(response, self.letting.title)
        self.assertContains(response, self.letting.address.street)

    def test_unknown_letting_returns_404(self):
        """Return a not-found response when the letting does not exist."""
        url = reverse('lettings:letting', args=[9999])

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)
