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
produits par le module standard `logging`. Récupérer le DSN dans les paramètres
du projet Sentry, rubrique **Client Keys (DSN)**, puis le fournir à
l'application par une variable d'environnement. Le DSN et les autres valeurs
propres à un environnement ne doivent jamais être ajoutés au dépôt.

Configuration locale sous PowerShell :

- `$env:SENTRY_DSN="DSN fourni par le projet Sentry"`
- `$env:SENTRY_ENVIRONMENT="development"`
- `$env:SENTRY_TRACES_SAMPLE_RATE="1.0"`
- `python manage.py runserver`

Le serveur doit être lancé depuis le terminal dans lequel ces variables ont
été définies : elles sont transmises au processus Django, puis lues par
`settings.py`. Fermer ce terminal supprime ces valeurs de la session locale.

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

La collecte automatique n'envoie pas les identités utilisateur, cookies,
paramètres d'URL, corps HTTP ni variables locales de pile. Les logs ne doivent
jamais contenir de mot de passe, jeton, DSN ou donnée personnelle inutile. Les
logs applicatifs de niveau `WARNING` et supérieur sont transmis à Sentry. Les
logs `INFO` et supérieurs sont conservés comme fils d'Ariane. Les loggers
techniques `django.server` et
`django.utils.autoreload` sont exclus des logs autonomes pour ne pas envoyer
chaque requête de fichier statique ou rechargement local. Les logs `ERROR` et
supérieurs créent aussi un événement dans **Issues**.

Les ressources métier absentes et le gestionnaire de page 404 produisent un
log `WARNING`. Le log centralisé de la page 404 contient uniquement le code
HTTP, la méthode de requête et le modèle de route Django lorsqu'il est connu ;
le chemin demandé n'est pas journalisé afin d'éviter l'envoi d'une donnée
personnelle placée dans une URL.

Pour la production, définir au minimum `DJANGO_DEBUG=False`, une valeur secrète
et unique dans `DJANGO_SECRET_KEY`, `SENTRY_DSN`,
`SENTRY_ENVIRONMENT=production`, `SENTRY_RELEASE` et un taux de traces adapté.
Le démarrage est volontairement refusé si `DJANGO_SECRET_KEY` manque lorsque
le mode debug est désactivé.

La base locale reste SQLite. Lorsque `DJANGO_DEBUG=False`, l'application utilise
PostgreSQL et exige `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD` et
`POSTGRES_HOST`. `POSTGRES_PORT` vaut `5432` par défaut et
`POSTGRES_SSLMODE` vaut `require` par défaut. La CI force explicitement SQLite
pour rester indépendante de la base de production.

Pour vérifier les logs depuis un cas d'utilisation réel, lancer l'application
avec le DSN puis visiter `/lettings/999999/`. La page répond en 404 et le
message centralisé `Page not found.` doit apparaître dans **Logs**, au niveau
`WARNING`, avec `http.response.status_code=404`, `http.request.method=GET` et
`http.route=lettings/<int:letting_id>/`. Les avertissements ne créent pas
d'entrée dans **Issues**.

Pour vérifier la capture d'erreurs HTTP, ajouter uniquement le temps du test
une route disponible sous `DEBUG=True` qui lève une exception identifiable.
Confirmer dans **Issues** et **Traces** que l'erreur non gérée, l'URL, la pile
d'appels et la ligne du code applicatif sont présentes. Supprimer immédiatement
la route après la vérification : une route qui provoque volontairement une
erreur ne doit jamais être exposée en production ni conservée dans un commit.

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
- Pour la base de développement fournie uniquement, connectez-vous avec
  l'utilisateur `admin`, mot de passe `Abc1234!`.
- En production, le mot de passe est obligatoirement remplacé par la variable
  secrète `DJANGO_ADMIN_PASSWORD` avant le démarrage du serveur.

### Windows

Utilisation de PowerShell, comme ci-dessus sauf :

- Pour activer l'environnement virtuel, `.\venv\Scripts\Activate.ps1` 
- Remplacer `which <my-command>` par `(Get-Command <my-command>).Path`

## Déploiement

### Fonctionnement du pipeline

Le pipeline utilise exclusivement **GitHub Actions**. À chaque push et chaque
pull request, le travail `quality` installe les dépendances, exécute Flake8,
les tests, le seuil de couverture supérieur à 80 %, les contrôles Django et
la collecte des fichiers statiques.

Les branches autres que `master` s'arrêtent après ces contrôles. Après un push
sur `master`, et seulement si `quality` réussit :

1. `containerize` construit l'image Docker, puis publie dans Docker Hub les
   tags `damienla/oc-lettings:<hash-du-commit>` et
   `damienla/oc-lettings:latest` ;
2. `deploy` demande à Render de déployer le tag correspondant exactement au
   commit validé.

Le hash fournit un historique d'images immuables et permet de redéployer une
version antérieure. La release Sentry reçoit également ce hash pendant la
construction de l'image.

### Configuration requise

Créer un dépôt Docker Hub public nommé `damienla/oc-lettings`, puis créer un
jeton d'accès Docker Hub. Dans **GitHub > Settings > Secrets and variables >
Actions**, ajouter :

- `DOCKERHUB_TOKEN` : jeton Docker Hub disposant du droit d'écriture sur le
  dépôt d'images ;
- `RENDER_DEPLOY_HOOK_URL` : URL secrète du deploy hook fournie par Render.

Dans Render, créer un **Web Service** à partir de l'image publique
`docker.io/damienla/oc-lettings:latest`, désactiver l'auto-déploiement et
définir au minimum les variables suivantes :

La référence `latest` sert à connecter initialement le service Render. Lors
d'un push sur `master`, le workflow publie aussi l'image correspondant au hash
du commit et demande à Render de déployer précisément ce tag immuable.

- `DJANGO_DEBUG=False` ;
- `DJANGO_DATABASE_ENGINE=postgresql` ;
- `DJANGO_SECRET_KEY` : valeur longue, aléatoire et propre à la production ;
- `DJANGO_ALLOWED_HOSTS` : nom d'hôte Render, sans `https://` ;
- `DJANGO_CSRF_TRUSTED_ORIGINS` : URL Render complète avec `https://` ;
- `POSTGRES_DB` : nom de la base PostgreSQL ;
- `POSTGRES_USER` : utilisateur PostgreSQL ;
- `POSTGRES_PASSWORD` : mot de passe PostgreSQL ;
- `POSTGRES_HOST` : hôte du serveur PostgreSQL ;
- `POSTGRES_PORT=5432` ;
- `POSTGRES_SSLMODE=require` ;
- `DJANGO_ADMIN_PASSWORD` : mot de passe d'administration propre à la
  production ;
- `SENTRY_DSN` : DSN du projet Sentry ;
- `SENTRY_ENVIRONMENT=production` ;
- `SENTRY_TRACES_SAMPLE_RATE=0.1`.

Une clé Django aléatoire peut être générée localement sans l'afficher dans
l'historique Git :

```powershell
.\venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copier directement le résultat dans la variable secrète Render
`DJANGO_SECRET_KEY`.

`DJANGO_ADMIN_USERNAME` peut modifier le nom `admin` utilisé par défaut. Aucun
secret ne doit être écrit dans le workflow, le Dockerfile ou le dépôt Git.

Le développement local conserve la base SQLite fournie avec le projet. En
production, PostgreSQL est un service séparé et persistant : la base ne doit
pas être copiée dans l'image Docker. Le conteneur applique les migrations
existantes au démarrage avec `python manage.py migrate --noinput`. La création
du service PostgreSQL et la récupération de ses paramètres de connexion sont
des étapes manuelles réalisées par le propriétaire de l'environnement de
production.

### Lancer l'image publiée localement

Après la publication d'une image, cette commande PowerShell unique la
télécharge si nécessaire et lance le site uniquement avec Docker. Pour ce test
local, SQLite est forcé explicitement ; le déploiement de production utilise,
lui, PostgreSQL. Remplacer le hash du commit et le mot de passe :

```powershell
docker run --rm --name oc-lettings -p 8000:8000 -e DJANGO_DEBUG=False -e DJANGO_DATABASE_ENGINE=sqlite -e DJANGO_DATABASE_PATH=/tmp/oc-lettings.sqlite3 -e DJANGO_SECRET_KEY="<clé-locale>" -e DJANGO_ALLOWED_HOSTS="localhost,127.0.0.1" -e DJANGO_SECURE_SSL_REDIRECT=False -e DJANGO_ADMIN_PASSWORD="<mot-de-passe-admin>" damienla/oc-lettings:<hash-du-commit>
```

Ouvrir ensuite `http://localhost:8000`. Arrêter le conteneur avec
`docker stop oc-lettings`.

### Effectuer et vérifier un déploiement

1. Pousser les changements sur une branche et vérifier que seul `quality`
   s'exécute dans l'onglet **Actions** de GitHub.
2. Fusionner la branche dans `master`, puis pousser `master`.
3. Vérifier successivement les travaux `quality`, `containerize` et `deploy`.
4. Confirmer dans Docker Hub la présence de `latest` et du tag égal au hash du
   commit, puis vérifier dans Render que l'image déployée correspond à ce tag.
5. Sur l'URL publique, contrôler `/`, `/lettings/`, `/profiles/`,
   `/admin/login/` et `/static/css/styles.css`, puis comparer visuellement les
   pages publiques et l'administration avec le site local.
6. Vérifier dans Sentry que l'environnement est `production` et que la release
   correspond au hash déployé.

Pour revenir en arrière, redéployer depuis Render un tag Docker Hub associé à
un ancien hash de commit. Ne pas utiliser `latest` pour identifier une version
à restaurer.
