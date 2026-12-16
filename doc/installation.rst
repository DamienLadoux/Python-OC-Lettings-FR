Installation
============

Prerequisites
-------------

The following tools are required for local development:

* Git
* Python 3.8
* Docker Desktop (optional, for running the container)

Local Django installation
-------------------------

Clone the repository and create a virtual environment:

.. code-block:: powershell

   git clone <repository-url>
   cd Python-OC-Lettings-FR
   python -m venv venv
   .\venv\Scripts\Activate.ps1

Install the application dependencies:

.. code-block:: powershell

   python -m pip install --upgrade pip
   python -m pip install --requirement requirements.txt

Run the migrations and start the development server:

.. code-block:: powershell

   python manage.py migrate
   python manage.py runserver

The application is then available at ``http://127.0.0.1:8000/``.

Documentation dependencies
--------------------------

Documentation dependencies are intentionally separate from the application
dependencies:

.. code-block:: powershell

   python -m pip install --requirement doc/requirements.txt

The Sphinx configuration is in ``doc/conf.py`` and the documentation entry
point is ``doc/index.rst``.
