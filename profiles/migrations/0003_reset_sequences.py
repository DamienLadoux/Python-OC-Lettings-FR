"""Reset copied-model sequences after the data migration."""

from django.core.management.color import no_style
from django.db import migrations


def reset_sequences(apps, schema_editor):
    """Align database sequences with the explicit identifiers that were copied."""
    models = [
        apps.get_model('lettings', 'Address'),
        apps.get_model('lettings', 'Letting'),
        apps.get_model('profiles', 'Profile'),
    ]
    statements = schema_editor.connection.ops.sequence_reset_sql(
        no_style(),
        models,
    )
    for statement in statements:
        schema_editor.execute(statement)


class Migration(migrations.Migration):
    """Make subsequent inserts safe on database engines with sequences."""

    dependencies = [
        ('lettings', '0003_auto_20261203_1302'),
        ('profiles', '0002_copy_legacy_data'),
    ]

    operations = [
        migrations.RunPython(reset_sequences, migrations.RunPython.noop),
    ]
