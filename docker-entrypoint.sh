#!/bin/sh

set -eu

if [ -z "${DJANGO_ADMIN_PASSWORD:-}" ]; then
    echo "DJANGO_ADMIN_PASSWORD must be set before the container starts." >&2
    exit 1
fi

python manage.py migrate --noinput

python manage.py shell -c "
import os
from django.contrib.auth import get_user_model

username = os.environ.get('DJANGO_ADMIN_USERNAME', 'admin')
user, created = get_user_model().objects.get_or_create(username=username)
user.is_staff = True
user.is_superuser = True
if created:
    user.set_password(os.environ['DJANGO_ADMIN_PASSWORD'])
    user.save()
else:
    user.save(update_fields=['is_staff', 'is_superuser'])
"

exec gunicorn oc_lettings_site.wsgi:application \
    --bind "0.0.0.0:${PORT:-8000}" \
    --workers "${GUNICORN_WORKERS:-2}" \
    --timeout "${GUNICORN_TIMEOUT:-30}" \
    --access-logfile - \
    --error-logfile -
