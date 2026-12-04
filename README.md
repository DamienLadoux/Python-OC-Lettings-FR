## Résumé

Site web d'Orange County Lettings

## Développement local

### Prérequis

- Compte GitHub avec accès en lecture à ce repository
- Git CLI
- SQLite3 CLI
- Interpréteur Python, version 3.6 ou supérieure

Dans le reste de la documentation sur le développement local, il est supposé que la commande `python` de votre OS shell exécute l'interpréteur Python ci-dessus (à moins qu'un environnement virtuel ne soit activé).

### macOS / Linux

#### Cloner le repository

- `cd /path/to/put/project/in`
- `git clone https://github.com/OpenClassrooms-Student-Center/Python-OC-Lettings-FR.git`

#### Créer l'environnement virtuel

- `cd /path/to/Python-OC-Lettings-FR`
- `python -m venv venv`
- `apt-get install python3-venv` (Si l'étape précédente comporte des erreurs avec un paquet non trouvé sur Ubuntu)
- Activer l'environnement `source venv/bin/activate`
- Confirmer que la commande `python` exécute l'interpréteur Python dans l'environnement virtuel
`which python`
- Confirmer que la version de l'interpréteur Python est la version 3.6 ou supérieure `python --version`
- Confirmer que la commande `pip` exécute l'exécutable pip dans l'environnement virtuel, `which pip`
- Pour désactiver l'environnement, `deactivate`

#### Exécuter le site

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `pip install --requirement requirements.txt`
- `python manage.py runserver`
- Aller sur `http://localhost:8000` dans un navigateur.
- Confirmer que le site fonctionne et qu'il est possible de naviguer (vous devriez voir plusieurs profils et locations).

#### Linting

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `flake8`

#### Tests unitaires

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `pytest`

#### Couverture des tests

- `coverage erase`
- `coverage run -m pytest`
- `coverage report`

Le rapport exclut les tests et les migrations. La commande `coverage report`
échoue si la couverture est inférieure à 81 %.

#### Surveillance Sentry et journalisation

Sentry reçoit les erreurs non gérées, les traces de performance et les logs
produits par le module standard `logging`. Le DSN et les autres valeurs propres
à un environnement ne doivent jamais être ajoutés au dépôt.

Configuration locale sous PowerShell :

- `$env:SENTRY_DSN="DSN fourni par le projet Sentry"`
- `$env:SENTRY_ENVIRONMENT="development"`
- `$env:SENTRY_TRACES_SAMPLE_RATE="1.0"`
- `python manage.py runserver`

Sous macOS ou Linux, utiliser les mêmes noms avec `export`, par exemple
`export SENTRY_ENVIRONMENT=development`.

Variables disponibles :

- `SENTRY_DSN` active l'envoi vers Sentry ; sans cette variable, l'application
  continue de fonctionner sans envoyer de données ;
- `SENTRY_ENVIRONMENT` distingue notamment `development`, `staging` et
  `production` ;
- `SENTRY_RELEASE` associe les erreurs à une version déployée, idéalement le
  hash du commit ;
- `SENTRY_TRACES_SAMPLE_RATE` vaut `1.0` par défaut en développement et `0.1`
  lorsque `DJANGO_DEBUG=False` ;
- `DJANGO_LOG_LEVEL` contrôle le seuil des logs de la console et vaut `INFO`
  par défaut.

La configuration n'envoie pas les identités utilisateur, cookies, paramètres
d'URL, corps HTTP ni variables locales de pile. Les logs ne doivent jamais
contenir de mot de passe, jeton, DSN ou donnée personnelle inutile. Les
ressources métier absentes produisent un log `WARNING` ; les logs `ERROR` et
supérieurs créent aussi un événement Sentry.

Pour la production, définir au minimum `DJANGO_DEBUG=False`, une valeur secrète
et unique dans `DJANGO_SECRET_KEY`, `SENTRY_DSN`,
`SENTRY_ENVIRONMENT=production`, `SENTRY_RELEASE` et un taux de traces adapté.
Le démarrage est volontairement refusé si `DJANGO_SECRET_KEY` manque lorsque
le mode debug est désactivé.

Pour vérifier l'intégration, lancer l'application avec le DSN, provoquer une
exception identifiable depuis une route temporaire, puis confirmer dans les
pages **Issues**, **Traces** et **Logs** du projet Sentry que l'erreur, sa pile
et la requête sont présentes. Supprimer ensuite immédiatement cette route de
test : une route qui provoque volontairement une erreur ne doit jamais être
exposée en production.

#### Base de données

- `cd /path/to/Python-OC-Lettings-FR`
- Ouvrir une session shell `sqlite3`
- Se connecter à la base de données `.open oc-lettings-site.sqlite3`
- Afficher les tables dans la base de données `.tables`
- Afficher les colonnes dans le tableau des profils, `pragma table_info(Python-OC-Lettings-FR_profile);`
- Lancer une requête sur la table des profils, `select user_id, favorite_city from
  Python-OC-Lettings-FR_profile where favorite_city like 'B%';`
- `.quit` pour quitter

#### Panel d'administration

- Aller sur `http://localhost:8000/admin`
- Connectez-vous avec l'utilisateur `admin`, mot de passe `Abc1234!`

### Windows

Utilisation de PowerShell, comme ci-dessus sauf :

- Pour activer l'environnement virtuel, `.\venv\Scripts\Activate.ps1` 
- Remplacer `which <my-command>` par `(Get-Command <my-command>).Path`
