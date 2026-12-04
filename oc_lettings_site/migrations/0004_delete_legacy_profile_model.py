"""Remove the historical Profile table after its data transfer."""

from django.db import migrations


class Migration(migrations.Migration):
    """Delete the obsolete Profile model state."""

    dependencies = [
        (
            'oc_lettings_site',
            '0003_disable_legacy_profile_reverse_relation',
        ),
        ('profiles', '0002_copy_legacy_data'),
    ]

    operations = [
        migrations.DeleteModel(
            name='Profile',
        ),
    ]
