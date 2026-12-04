"""Copy historical profile rows to the modular application."""

from django.db import migrations


def copy_legacy_profiles(apps, schema_editor):
    """Copy legacy profiles while preserving identifiers and users.

    Args:
        apps: Historical Django application registry for this migration state.
        schema_editor: Active schema editor providing the database alias.

    Returns:
        None.
    """
    legacy_profile = apps.get_model('oc_lettings_site', 'Profile')
    profile = apps.get_model('profiles', 'Profile')
    database_alias = schema_editor.connection.alias

    for old_profile in legacy_profile.objects.using(database_alias).all():
        profile.objects.using(database_alias).create(
            id=old_profile.id,
            user_id=old_profile.user_id,
            favorite_city=old_profile.favorite_city,
        )


def restore_legacy_profiles(apps, schema_editor):
    """Restore current profile data to the legacy table before rollback.

    Args:
        apps: Historical Django application registry for this migration state.
        schema_editor: Active schema editor providing the database alias.

    Returns:
        None.
    """
    legacy_profile = apps.get_model('oc_lettings_site', 'Profile')
    profile = apps.get_model('profiles', 'Profile')
    database_alias = schema_editor.connection.alias

    legacy_profile.objects.using(database_alias).all().delete()

    for new_profile in profile.objects.using(database_alias).all():
        legacy_profile.objects.using(database_alias).create(
            id=new_profile.id,
            user_id=new_profile.user_id,
            favorite_city=new_profile.favorite_city,
        )

    profile.objects.using(database_alias).all().delete()


class Migration(migrations.Migration):
    """Run the reversible transfer of historical profile data."""

    dependencies = [
        ('profiles', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(
            copy_legacy_profiles,
            reverse_code=restore_legacy_profiles,
        ),
    ]
