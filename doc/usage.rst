Usage
=====

Public pages
------------

The main public routes are:

* ``/`` — home page;
* ``/lettings/`` — list of available lettings;
* ``/lettings/<id>/`` — details of one letting;
* ``/profiles/`` — list of user profiles;
* ``/profiles/<username>/`` — details of one profile;
* ``/admin/`` — Django administration login.

The application does not expose a separate REST API. The routes above are
Django HTML views.

Administration
--------------

The administration interface is available at ``/admin/``. In production, the
administrator password is supplied through the ``DJANGO_ADMIN_PASSWORD``
environment variable and must not be stored in the repository.

Testing and quality checks
--------------------------

Run the local checks with:

.. code-block:: powershell

   python -m flake8
   python -m coverage run -m pytest
   python -m coverage report

The CI pipeline applies the same checks and requires coverage above 80%.
