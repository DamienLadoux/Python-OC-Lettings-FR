Architecture
============

Django structure
----------------

The project is split into three Django applications:

``oc_lettings_site``
   Project configuration, root URL routing, settings and custom error views.

``lettings``
   Property and address models, views, templates and routes.

``profiles``
   User profile model, views, templates and routes.

Data model
----------

The main relationships are:

* a ``Letting`` has one associated ``Address``;
* a ``Profile`` has one associated Django ``User``;
* a profile stores an optional ``favorite_city`` value.

The database engine is selected through environment variables. SQLite is the
default local database. PostgreSQL is required for the production deployment.
Migrations are applied automatically when the production container starts.
The data-copy migrations preserve legacy identifiers and the follow-up
sequence migration realigns PostgreSQL sequences before new rows are created.

Static files
------------

Static assets are stored in ``static/``. Django collects them into
``staticfiles/`` during the CI checks and when the Docker image is built.
WhiteNoise serves the collected files from the deployed application.

Monitoring
----------

Sentry is enabled when ``SENTRY_DSN`` is configured. The environment is
identified with ``SENTRY_ENVIRONMENT`` and the deployed release can be tied to
the Git commit using ``SENTRY_RELEASE``. HTTP query-string values are redacted
from log messages before they are forwarded to Sentry.
