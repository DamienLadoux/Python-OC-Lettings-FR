"""Disable the obsolete reverse relation before moving Profile."""

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    """Avoid a temporary collision on Django's User.profile accessor."""

    dependencies = [
        ('oc_lettings_site', '0002_delete_legacy_lettings_models'),
    ]

    operations = [
        migrations.AlterField(
            model_name='profile',
            name='user',
            field=models.OneToOneField(
                on_delete=django.db.models.deletion.CASCADE,
                related_name='+',
                to=settings.AUTH_USER_MODEL,
            ),
        ),
    ]
