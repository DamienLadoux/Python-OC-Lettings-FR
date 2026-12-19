"""Configure Django for the Orange County Lettings website."""

import logging
import os
import re

from pathlib import Path

import sentry_sdk
from django.core.exceptions import ImproperlyConfigured
from sentry_sdk.integrations.logging import LoggingIntegration, ignore_logger

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/3.0/howto/deployment/checklist/

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.environ.get('DJANGO_DEBUG', 'True').lower() == 'true'

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')
if not SECRET_KEY:
    if not DEBUG:
        raise ImproperlyConfigured(
            'DJANGO_SECRET_KEY must be set when DJANGO_DEBUG is false.'
        )
    SECRET_KEY = 'development-only-secret-key'

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get('DJANGO_ALLOWED_HOSTS', '').split(',')
    if host.strip()
]
if not DEBUG and not ALLOWED_HOSTS:
    raise ImproperlyConfigured(
        'DJANGO_ALLOWED_HOSTS must be set when DJANGO_DEBUG is false.'
    )

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get('DJANGO_CSRF_TRUSTED_ORIGINS', '').split(',')
    if origin.strip()
]


# Application definition

INSTALLED_APPS = [
    'oc_lettings_site.apps.OCLettingsSiteConfig',
    'lettings.apps.LettingsConfig',
    'profiles.apps.ProfilesConfig',

    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'oc_lettings_site.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'oc_lettings_site.wsgi.application'


# Database
# https://docs.djangoproject.com/en/3.0/ref/settings/#databases

DATABASE_ENGINE = os.environ.get(
    'DJANGO_DATABASE_ENGINE',
    'sqlite' if DEBUG else 'postgresql',
).lower()

if DATABASE_ENGINE == 'sqlite':
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': os.environ.get(
                'DJANGO_DATABASE_PATH',
                os.path.join(BASE_DIR, 'oc-lettings-site.sqlite3'),
            ),
        }
    }
elif DATABASE_ENGINE in {'postgres', 'postgresql'}:
    POSTGRES_REQUIRED_SETTINGS = (
        'POSTGRES_DB',
        'POSTGRES_USER',
        'POSTGRES_PASSWORD',
        'POSTGRES_HOST',
    )
    missing_postgres_settings = [
        setting
        for setting in POSTGRES_REQUIRED_SETTINGS
        if not os.environ.get(setting)
    ]
    if missing_postgres_settings:
        raise ImproperlyConfigured(
            'Missing PostgreSQL settings: '
            + ', '.join(missing_postgres_settings)
        )

    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': os.environ['POSTGRES_DB'],
            'USER': os.environ['POSTGRES_USER'],
            'PASSWORD': os.environ['POSTGRES_PASSWORD'],
            'HOST': os.environ['POSTGRES_HOST'],
            'PORT': os.environ.get('POSTGRES_PORT', '5432'),
            'OPTIONS': {
                'sslmode': os.environ.get('POSTGRES_SSLMODE', 'require'),
                'options': '-c timezone=UTC',
            },
        }
    }
else:
    raise ImproperlyConfigured(
        'DJANGO_DATABASE_ENGINE must be sqlite or postgresql.'
    )


# Password validation
# https://docs.djangoproject.com/en/3.0/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/3.0/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_L10N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/3.0/howto/static-files/

STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / "static"]
STATICFILES_STORAGE = (
    'whitenoise.storage.CompressedStaticFilesStorage'
)


# Reverse-proxy security

if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SECURE_SSL_REDIRECT = (
        os.environ.get('DJANGO_SECURE_SSL_REDIRECT', 'True').lower()
        == 'true'
    )
    SECURE_HSTS_SECONDS = int(
        os.environ.get('DJANGO_SECURE_HSTS_SECONDS', '3600')
    )
    SECURE_REFERRER_POLICY = 'same-origin'
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True


# Logging

LOG_LEVEL = os.environ.get('DJANGO_LOG_LEVEL', 'INFO')


class RedactHttpQueryFilter(logging.Filter):
    """Remove query-string values from messages before they are forwarded."""

    query_string_pattern = re.compile(r"\?[^\s'\"]*")

    def filter(self, record):
        """Keep the log record while removing URL query-string contents."""
        message = record.getMessage()
        record.msg = self.query_string_pattern.sub('?[REDACTED]', message)
        record.args = ()
        return True


LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'filters': {
        'redact_http_query': {
            '()': 'oc_lettings_site.settings.RedactHttpQueryFilter',
        },
    },
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {name} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
            'filters': ['redact_http_query'],
        },
    },
    'root': {
        'handlers': ['console'],
        'level': LOG_LEVEL,
    },
}


# Sentry

SENTRY_DSN = os.environ.get('SENTRY_DSN')

if SENTRY_DSN:
    ignore_logger('django.server')
    ignore_logger('django.utils.autoreload')
    sentry_sdk.init(
        dsn=SENTRY_DSN,
        environment=os.environ.get('SENTRY_ENVIRONMENT', 'development'),
        release=os.environ.get('SENTRY_RELEASE'),
        integrations=[
            LoggingIntegration(
                level=logging.WARNING,
                breadcrumb_level=logging.INFO,
                event_level=logging.ERROR,
            ),
        ],
        data_collection={
            'user_info': False,
            'cookies': {'mode': 'off'},
            'http_bodies': [],
            'url_query_params': {'mode': 'off'},
            'stack_frame_variables': False,
        },
        traces_sample_rate=float(
            os.environ.get(
                'SENTRY_TRACES_SAMPLE_RATE',
                '1.0' if DEBUG else '0.1',
            )
        ),
    )
