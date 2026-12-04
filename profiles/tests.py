"""Test the profiles model, URLs, views, and administration."""

from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from .models import Profile


class ProfileModelTests(TestCase):
    """Verify the model moved to the profiles application."""

    def setUp(self):
        """Create a user and profile for each test."""
        self.user = get_user_model().objects.create_user(username='test-user')
        self.profile = Profile.objects.create(
            user=self.user,
            favorite_city='Paris',
        )

    def test_string_representation_and_reverse_relation(self):
        """Expose the username and the normal user.profile relation."""
        self.assertEqual(str(self.profile), 'test-user')
        self.assertEqual(self.user.profile, self.profile)

    def test_model_is_registered_in_admin(self):
        """Expose the moved model in the Django administration."""
        self.assertIn(Profile, admin.site._registry)

    def test_profile_rejects_overlong_favorite_city(self):
        """Reject a favorite city longer than the model limit."""
        self.profile.favorite_city = 'x' * 65

        with self.assertRaises(ValidationError) as error:
            self.profile.full_clean()

        self.assertIn('favorite_city', error.exception.message_dict)


class ProfileViewTests(TestCase):
    """Verify the namespaced profile routes and their pages."""

    def setUp(self):
        """Create a profile displayed by the list and detail pages."""
        user = get_user_model().objects.create_user(
            username='profile-user',
            first_name='Ada',
            last_name='Lovelace',
            email='ada@example.com',
        )
        self.profile = Profile.objects.create(
            user=user,
            favorite_city='London',
        )

    def test_index_route_and_template(self):
        """List profiles through the application namespace."""
        url = reverse('profiles:index')

        response = self.client.get(url)

        self.assertEqual(url, '/profiles/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'profiles/index.html')
        self.assertContains(response, self.profile.user.username)

    def test_detail_route_and_template(self):
        """Display a profile through the application namespace."""
        url = reverse(
            'profiles:profile',
            args=[self.profile.user.username],
        )

        response = self.client.get(url)

        expected_url = f'/profiles/{self.profile.user.username}/'
        self.assertEqual(url, expected_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'profiles/profile.html')
        self.assertContains(response, self.profile.user.username)
        self.assertContains(response, self.profile.favorite_city)

    def test_unknown_profile_returns_404(self):
        """Return a not-found response when the profile does not exist."""
        url = reverse('profiles:profile', args=['unknown-user'])

        with self.assertLogs('profiles.views', level='WARNING') as logs:
            response = self.client.get(url)

        self.assertEqual(response.status_code, 404)
        self.assertIn('Profile not found.', logs.output[0])
