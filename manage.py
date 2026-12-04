"""Command-line entry point for Django administrative tasks."""

import os
import sys


def main():
    """Run the Django command supplied on the command line.

    Returns:
        None.

    Raises:
        ImportError: If Django cannot be imported in the active environment.
    """

    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'oc_lettings_site.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
