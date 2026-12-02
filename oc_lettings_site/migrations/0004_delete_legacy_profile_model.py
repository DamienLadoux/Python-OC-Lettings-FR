from django.db import migrations


class Migration(migrations.Migration):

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
