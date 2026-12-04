"""Copy historical address and letting rows to the modular application."""

from django.db import migrations


def copy_legacy_lettings(apps, schema_editor):
    """Copy legacy lettings while preserving identifiers and relationships.

    Args:
        apps: Historical Django application registry for this migration state.
        schema_editor: Active schema editor providing the database alias.

    Returns:
        None.
    """
    legacy_address = apps.get_model('oc_lettings_site', 'Address')
    legacy_letting = apps.get_model('oc_lettings_site', 'Letting')
    address = apps.get_model('lettings', 'Address')
    letting = apps.get_model('lettings', 'Letting')
    database_alias = schema_editor.connection.alias

    for old_address in legacy_address.objects.using(database_alias).all():
        address.objects.using(database_alias).create(
            id=old_address.id,
            number=old_address.number,
            street=old_address.street,
            city=old_address.city,
            state=old_address.state,
            zip_code=old_address.zip_code,
            country_iso_code=old_address.country_iso_code,
        )

    for old_letting in legacy_letting.objects.using(database_alias).all():
        letting.objects.using(database_alias).create(
            id=old_letting.id,
            title=old_letting.title,
            address_id=old_letting.address_id,
        )


def restore_legacy_lettings(apps, schema_editor):
    """Restore current letting data to the legacy tables before rollback.

    Args:
        apps: Historical Django application registry for this migration state.
        schema_editor: Active schema editor providing the database alias.

    Returns:
        None.
    """
    legacy_address = apps.get_model('oc_lettings_site', 'Address')
    legacy_letting = apps.get_model('oc_lettings_site', 'Letting')
    address = apps.get_model('lettings', 'Address')
    letting = apps.get_model('lettings', 'Letting')
    database_alias = schema_editor.connection.alias

    legacy_letting.objects.using(database_alias).all().delete()
    legacy_address.objects.using(database_alias).all().delete()

    for new_address in address.objects.using(database_alias).all():
        legacy_address.objects.using(database_alias).create(
            id=new_address.id,
            number=new_address.number,
            street=new_address.street,
            city=new_address.city,
            state=new_address.state,
            zip_code=new_address.zip_code,
            country_iso_code=new_address.country_iso_code,
        )

    for new_letting in letting.objects.using(database_alias).all():
        legacy_letting.objects.using(database_alias).create(
            id=new_letting.id,
            title=new_letting.title,
            address_id=new_letting.address_id,
        )

    letting.objects.using(database_alias).all().delete()
    address.objects.using(database_alias).all().delete()


class Migration(migrations.Migration):
    """Run the reversible transfer of historical letting data."""

    dependencies = [
        ('lettings', '0001_initial'),
        ('oc_lettings_site', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(
            copy_legacy_lettings,
            reverse_code=restore_legacy_lettings,
        ),
    ]
