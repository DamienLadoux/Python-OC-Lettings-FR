Overview
========

OC Lettings is a Django website for browsing property lettings and user
profiles. It provides public pages for the catalogue and profiles, together
with the standard Django administration interface.

The application uses SQLite during local development and PostgreSQL in
production. It is packaged as a Docker image and deployed to Render through a
GitHub Actions pipeline.

Main technologies
-----------------

* Python 3.8
* Django 3.0
* SQLite for local development
* PostgreSQL for production
* Docker and Gunicorn
* GitHub Actions, Docker Hub and Render
* Sphinx and Read the Docs
