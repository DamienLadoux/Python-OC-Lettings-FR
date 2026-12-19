Deployment
==========

High-level workflow
-------------------

GitHub Actions runs the ``quality`` job for pushes and pull requests. It
installs the Python dependencies, runs linting, tests, coverage and Django
checks, and validates static files.

Only a successful push to ``master`` continues to the deployment stages:

1. ``containerize`` builds the Docker image and pushes both the commit SHA tag
   and the ``latest`` tag to Docker Hub.
2. ``deploy`` asks Render to deploy the image identified by the commit SHA.

Other branches run quality checks only.

Required configuration
----------------------

GitHub Actions requires these repository secrets:

``DOCKERHUB_TOKEN``
   Docker Hub token with permission to push the image.

``RENDER_DEPLOY_HOOK_URL``
   Render deploy hook URL.

The Render web service must define the Django, PostgreSQL and Sentry
environment variables described in the project's deployment instructions.
Secrets must be configured in the hosting platform and must never be written
to the repository.

Initial production data
-----------------------

The production PostgreSQL database is independent from the local SQLite
database and starts empty when a new database service is created. Import the
anonymised initial dataset once, after migrations have run, using the
production connection settings. Do not import the dataset automatically at
every container start, because that would duplicate or overwrite production
data.

The container applies migrations at startup. The sequence migration is
required because the historical data-copy migrations preserve primary-key
values. It keeps subsequent PostgreSQL inserts from reusing an existing ID.

Administrator password
----------------------

``DJANGO_ADMIN_PASSWORD`` is required when the container starts and is used
only when the configured administrator account is created. A later restart
does not overwrite a password changed in the Django administration. Change an
existing password through an explicit Django password-management procedure.

Manual verification
-------------------

After deployment, verify the home page, public catalogue, profiles,
``/admin/login/`` and a static file such as ``/static/css/styles.css``.
Compare the public and administration pages with the local version. Confirm
that migrations have completed and that the Sentry environment is
``production``.

Before a migration or rollback in production, create a PostgreSQL backup.
Prefer deploying a corrected forward migration or restoring a known-good
backup/image rather than relying on an application migration rollback that
could remove rows from the current tables.

Documentation hosting
---------------------

Read the Docs uses ``.readthedocs.yaml`` at the repository root. It installs
``doc/requirements.txt`` and builds ``doc/conf.py``. Once the repository is
connected to Read the Docs, each Git push triggers a new documentation build.
