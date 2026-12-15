# Suivi de travail — OC Lettings

## Source de vérité pour l'étape 1

L'annexe du cahier des charges transmise le 2 décembre 2026 confirme les noms
des applications métier au pluriel : `lettings` et `profiles`. Il n'y a donc
plus d'ambiguïté avec les variantes `letting` et `profile` mentionnées dans
les documents antérieurs.

Le package de configuration existant doit conserver son nom réel,
`oc_lettings_site` (avec `lettings` au pluriel), ainsi que
`ROOT_URLCONF = 'oc_lettings_site.urls'`. La forme `oc_letting_site` présente
dans une ligne d'`AGENTS.md` est une coquille et ne doit pas provoquer de
renommage.

Exigences confirmées pour cette pure refactorisation :

- créer/utiliser `lettings` pour `Address` et `Letting` ;
- créer/utiliser `profiles` pour `Profile` ;
- transférer les données existantes par des migrations Django, sans SQL brut
  ni `RunSQL()` ;
- supprimer les anciennes tables uniquement après transfert et vérification
  des données ;
- déplacer les templates dans les dossiers propres à chaque application ;
- déplacer les URL et vues métier dans les nouvelles applications, créer les
  espaces de noms et conserver les chemins publics existants ;
- renommer les vues `lettings_index` et `profiles_index` en `index`, et leurs
  templates respectifs en `index.html` ;
- retirer d'`oc_lettings_site` uniquement les fichiers devenus inutiles après
  vérification de toutes leurs références ;
- préserver strictement l'apparence, les fonctionnalités, les données et
  l'administration ; conserver pytest et Flake8 opérationnels.

## État observé avant poursuite

- Branche : `refactor/modular-architecture`, suivie sur
  `origin/refactor/modular-architecture` ; dernier commit observé : `1c917e7`.
- Environnement à utiliser : `venv\Scripts\python.exe` dans la racine du
  dépôt, sous Python 3.8.10. Ne pas utiliser le `.venv` Python 3.14 situé dans
  le dossier parent `Project13`.
- `lettings` et `profiles` existent et figurent dans `INSTALLED_APPS`.
  `lettings` contient désormais les nouveaux modèles `Address` et `Letting` ;
  `profiles` est encore un squelette Django.
- Les modèles historiques `Address`, `Letting` et `Profile`, les vues et toutes
  les URL métier sont encore dans `oc_lettings_site`. Les anciens modèles
  `Address` et `Letting` ne doivent pas encore être supprimés.
- Tous les templates sont encore dans le dossier global `templates/`.
- Les migrations `lettings/0001_initial` et
  `lettings/0002_copy_legacy_data` ont été créées et appliquées localement.
  La seconde utilise `RunPython`, sans SQL brut, et conserve les clés
  primaires et les relations vers les adresses.

## Validation du lot de migration `lettings`

Contrôles exécutés le 2 décembre 2026 avec Python 3.8.10 :

- référence avant migration : 6 adresses, 6 locations, 4 profils et aucune
  location sans adresse ;
- après migration : 6 nouvelles adresses et 6 nouvelles locations ;
- comparaison de tous les champs des adresses : identique ;
- comparaison des identifiants, titres et `address_id` des locations :
  identique ;
- `python manage.py check` : réussi ;
- `python manage.py makemigrations --check --dry-run` : aucun changement
  détecté ;
- `pytest` : 1 test réussi (seulement le test factice historique) ;
- Flake8 : toujours en échec sur 25 violations préexistantes hors du nouveau
  fichier de modèles ; le squelette `lettings/models.py` ne produit plus son
  ancienne erreur d'import inutilisé.

## Finalisation de l'application `lettings`

La tranche suivante a été réalisée le 2 décembre 2026 :

- les vues de liste et de détail utilisent `lettings.models.Letting` ;
- les routes sont dans `lettings/urls.py`, sous l'espace de noms `lettings` ;
- les chemins publics `/lettings/` et `/lettings/<id>/` sont inchangés ;
- les templates sont dans `lettings/templates/lettings/` et les anciens
  templates globaux ont été supprimés ;
- tous les liens utilisent `lettings:index` ou `lettings:letting` ;
- `Address` et `Letting` sont enregistrés dans l'administration depuis
  `lettings/admin.py` ;
- 4 tests ciblés couvrent les modèles, l'administration, les URL et les vues ;
- la migration de copie possède maintenant une opération inverse testée ;
- `oc_lettings_site/0002_delete_legacy_lettings_models` dépend explicitement
  de la migration de copie, puis supprime les anciennes tables.

Validation après suppression : les anciennes tables sont absentes, les
nouvelles tables conservent 6 adresses et 6 locations avec les relations
`(1,1)` à `(6,6)`, et les cinq pages publiques contrôlées répondent en 200.
`python manage.py check`, le contrôle des migrations et les 5 tests réussissent.
Un aller-retour des migrations a également été validé sur une copie temporaire
de la base, supprimée après le test. Flake8 reste en échec sur 17 violations
préexistantes dans `settings.py`, les vues historiques et le squelette
`profiles`; aucune violation ne vient de l'application `lettings`.

## Finalisation de l'application `profiles`

Le déplacement de `Profile` a été réalisé le 2 décembre 2026 selon la même
méthode contrôlée :

- `oc_lettings_site/0003_disable_legacy_profile_reverse_relation` désactive
  temporairement l'accès inverse de l'ancien modèle pour éviter le conflit
  entre les deux relations `User.profile` ;
- `profiles/0001_initial` crée la nouvelle table et
  `profiles/0002_copy_legacy_data` copie les profils avec leurs identifiants,
  `user_id` et villes favorites ;
- la migration de données possède une opération inverse testée ;
- les vues, URL, templates, liens et l'administration utilisent maintenant
  l'application `profiles` et son espace de noms ;
- les chemins publics `/profiles/` et `/profiles/<username>/` sont inchangés ;
- `oc_lettings_site/0004_delete_legacy_profile_model` supprime l'ancienne
  table après la copie ;
- les fichiers désormais inutiles `oc_lettings_site/admin.py`,
  `oc_lettings_site/models.py` et `oc_lettings_site/tests.py` ont été retirés.

Validation finale de l'architecture modulaire : 6 adresses, 6 locations et
4 profils sont conservés ; les anciennes tables métier sont absentes ; les
pages d'accueil, de locations et de profils répondent en 200 ; l'admin répond
par la redirection de connexion attendue ; `python manage.py check`, le
contrôle des migrations, les 8 tests et Flake8 réussissent. Le retour arrière
et la réapplication des migrations `profiles` ont été validés sur une copie
temporaire de la base, supprimée après le test.

L'étape 1 d'architecture modulaire est terminée. Ne pas entamer automatiquement
l'étape 2 sans demande explicite.

## Étape 2 — premier lot qualité, erreurs et tests

Travail lancé le 3 décembre 2026 à la demande de l'utilisateur :

- `coverage==7.6.1` a été ajouté aux prérequis, sans modifier `setup.cfg` ;
- la mesure initiale était de 91 % avec 8 tests, en excluant les tests et les
  migrations du rapport ;
- le test factice historique avait déjà été supprimé pendant l'étape 1 ;
- des tests ont été ajoutés pour l'accueil, la pluralisation, les objets
  `Letting`/`Profile` absents et les gestionnaires 404/500 ;
- les vues de détail utilisent maintenant `get_object_or_404` ;
- des pages `404.html` et `500.html` personnalisées et leurs gestionnaires ont
  été ajoutés, avec une vérification 404 sous `DEBUG=False` ;
- `Address.Meta.verbose_name_plural = 'addresses'` corrige `Addresss` dans
  l'administration ; la migration `lettings/0003_auto_20261203_1302.py` ne
  modifie que l'état de cette métadonnée et a été appliquée localement ;
- des docstrings concises ont été ajoutées aux modules, classes et fonctions
  Python du projet ; un contrôle AST ne signale plus aucun oubli.

Après ce premier lot, 14 tests passent, Flake8 passe sans modification de sa
configuration, `manage.py check` réussit et la couverture mesurée est de 93 %.
Le reste de l'étape 2 (scénarios complémentaires et seuil de couverture dans la
CI) doit attendre la prochaine demande.

### Complément de validation du 4 décembre 2026

- le test 500 appelle désormais une route de test qui lève une exception et
  vérifie tout le parcours HTTP sous `DEBUG=False` jusqu'au template `500.html` ;
- trois tests de validation ciblés couvrent les règles principales d'`Address`,
  la longueur du titre de `Letting` et celle de la ville de `Profile` ;
- `.coveragerc` limite la mesure aux trois applications, exclut tests et
  migrations, affiche les lignes manquantes et impose `fail_under = 81` ;
- les commandes de couverture sont documentées dans le `README` ;
- audit complet réussi : 17 tests, couverture 93 %, Flake8, contrôle Django et
  contrôle des migrations ; les 6 adresses, 6 locations et 4 profils sont
  toujours présents et aucune docstring ne manque.

### Audit des docstrings du 4 décembre 2026

Les docstrings ont été relues selon la convention transmise par l'utilisateur :
résumé à l'impératif terminé par un point, puis informations utiles sur les
paramètres, retours et exceptions. Les vues, fonctions de migration, modèles et
point d'entrée `manage.py` ont été précisés. Les tests conservent une docstring
courte lorsqu'ils ne reçoivent aucun paramètre métier et ne retournent aucune
valeur utile. Un contrôle AST confirme que chaque module, classe et fonction a
une docstring dont le résumé se termine par un point.

## Garde-fous pour la reprise

Avant toute modification, établir une référence vérifiée : état Git,
interpréteur actif, `python manage.py check`, tests, Flake8, inventaire et
comptage des données existantes. Ne noter un contrôle comme réussi qu'après
son exécution réelle.

Prévoir des migrations ordonnées et inspectables : création des nouvelles
tables, migration de données avec les opérations Django adaptées (par exemple
`RunPython`), vérification des identifiants et relations, puis seulement
suppression des anciens modèles/tables. Préserver notamment les clés primaires,
la relation `Letting.address` et la relation `Profile.user`.

Organisation cible des templates à confirmer lors de l'implémentation :
`lettings/templates/lettings/` et `profiles/templates/profiles/`, afin d'éviter
les collisions entre les deux fichiers nommés `index.html`. Les URL racines
doivent inclure les URL propres aux applications avec leurs espaces de noms,
sans changer les chemins visibles par les utilisateurs.

## Étape 3 — Sentry et journalisation

Travail réalisé le 4 décembre 2026 :

- le projet distant Sentry `oc-lettings-site`, de plateforme `python-django`,
  a été créé dans l'organisation de l'utilisateur avec son accord explicite ;
- `sentry-sdk==3.0.2`, dernière version PyPI compatible avec Python 3.8 au
  moment de l'intégration, a été ajouté à `requirements.txt` ;
- le SDK est initialisé dans `settings.py` uniquement lorsque `SENTRY_DSN` est
  défini ; aucune valeur de DSN, aucun jeton ni code de handoff n'est stocké
  dans le dépôt ;
- les variables `SENTRY_ENVIRONMENT`, `SENTRY_RELEASE` et
  `SENTRY_TRACES_SAMPLE_RATE` configurent respectivement l'environnement, la
  version et l'échantillonnage des traces ; le taux par défaut est de `1.0` en
  développement et de `0.1` lorsque `DJANGO_DEBUG=False` ;
- la collecte automatique Sentry des identités utilisateur, cookies,
  paramètres d'URL, corps HTTP et variables locales de pile est désactivée
  pour limiter les données personnelles et sensibles envoyées ;
- le module standard `logging` écrit sur la console à partir du niveau défini
  par `DJANGO_LOG_LEVEL` (`INFO` par défaut). Sentry reçoit les logs applicatifs
  à partir de `INFO`, les conserve aussi comme fils d'Ariane et crée un
  événement à partir des logs `ERROR` et supérieurs. Les loggers techniques
  `django.server` et `django.utils.autoreload` sont exclus des logs autonomes ;
- les vues de détail journalisent au niveau `WARNING` les locations et profils
  absents ; le profil demandé n'est pas inclus dans le message afin d'éviter
  d'envoyer un nom d'utilisateur ; les tests 404 existants vérifient ces logs ;
- la clé Django historique codée en dur a été retirée. Une clé de développement
  non secrète reste disponible sous `DEBUG=True`, mais `DJANGO_SECRET_KEY` est
  obligatoire lorsque `DJANGO_DEBUG=False` ;
- le `README` documente la configuration locale, les variables à fournir en
  production, les choix de confidentialité et la méthode de vérification.

Vérification réelle de bout en bout : Django a été lancé avec le DSN récupéré
par la CLI Sentry, puis une route temporaire a levé l'exception identifiable
`Sentry test error 20261204-1419`. L'événement a été confirmé sous l'identifiant
`OC-LETTINGS-SITE-1` : exception `RuntimeError`, trace attachée et pile lisible
pointant vers la fonction temporaire avec son contexte source. Deux logs
`ERROR` de la requête HTTP 500 ont aussi été retrouvés dans Sentry. La route et
la fonction temporaires ont ensuite été supprimées du code.

Audit final après suppression de la route : 17 tests réussissent, couverture
93 %, Flake8 réussi, `manage.py check` réussi en développement et avec
`DJANGO_DEBUG=False`, aucune migration manquante, et aucune occurrence du DSN,
du code de handoff ou de la route temporaire dans les fichiers du dépôt.

Le déploiement de cette configuration et la définition de `SENTRY_RELEASE`
avec le hash du commit restent à effectuer pendant l'étape 4 CI/CD. Aucun
push n'a été effectué pour ce lot, isolé sur la branche
`feature/sentry-monitoring`.

### Vérifications complémentaires du 5 décembre 2026

Le chemin de journalisation métier a été vérifié depuis l'application réelle :
une requête vers `/lettings/999999/` a répondu en 404 et le message
`Letting not found.` est bien arrivé dans les logs Sentry. L'envoi initial au
niveau `INFO` faisait également remonter les requêtes de page, CSS, JavaScript,
images, polices et le rechargement du serveur de développement. Le seuil des
logs autonomes Sentry a donc été relevé à `WARNING`, tout en gardant les
`INFO` comme fils d'Ariane attachés aux erreurs. Une seconde requête réelle a
confirmé que les accès 200 et fichiers statiques restent dans la console sans
être envoyés comme logs Sentry.

Une nouvelle vérification HTTP de bout en bout a été effectuée avec une route
temporaire disponible uniquement en mode debug. La requête a répondu en 500 et
l'événement a été confirmé dans Sentry sous l'identifiant
`OC-LETTINGS-SITE-3` (`RuntimeError: Sentry HTTP verification 2026-12-05`).
L'événement contient l'URL de la requête, l'environnement `development`, la
release détectée, la trace et une pile lisible pointant vers la ligne exacte de
la vue applicative. Le serveur et la route temporaires ont ensuite été retirés.

Validation après nettoyage : 17 tests réussissent, couverture 93 %, Flake8
réussit, `manage.py check` ne signale aucun problème et aucune migration n'est
manquante. La base SQLite modifiée par la connexion à l'administration reste
un changement local distinct et ne doit pas être incluse dans un commit.

### Supervision centralisée des pages 404 — 6 décembre 2026

La journalisation des mutations de l'administration, jugée hors périmètre, a
été retirée avec son mixin et ses tests. Le gestionnaire personnalisé de page
404 produit désormais un log `WARNING` structuré contenant le code HTTP, la
méthode de requête et le modèle de route Django lorsqu'il est disponible. Le
chemin demandé n'est pas envoyé afin d'éviter de journaliser un éventuel nom
d'utilisateur ou une autre donnée personnelle placée dans l'URL.

Le gestionnaire 500 ne produit pas de log supplémentaire : l'intégration
Django de Sentry capture déjà l'exception non gérée avec sa pile, et un second
log de niveau `ERROR` créerait un incident en double.

Validation locale : 18 tests réussissent, couverture 92 %, Flake8 réussit,
`manage.py check` ne signale aucun problème et aucune migration n'est
manquante. La réception du nouveau log dans Sentry reste à confirmer depuis un
processus lancé avec `SENTRY_DSN`, cette variable n'étant pas disponible dans
la session d'exécution utilisée pour ces contrôles.

## Étape 4 — CI/CD et déploiement

Travail commencé le 13 décembre 2026 sur `feature/ci-cd`, après fusion locale
de `feature/sentry-monitoring` dans `master` par le commit de fusion `1be0fd7`.
Le dépôt distant reste exclusivement le fork personnel de l'utilisateur et
aucune pull request vers le dépôt OpenClassrooms ne doit être créée.

Décisions confirmées : GitHub Actions et non GitLab CI, registre Docker Hub
`damienla/oc-lettings`, et hébergement gratuit Render. Azure App Service a été
étudié mais écarté pour cette démonstration : son offre gratuite n'apporte pas
de persistance SQLite fiable et nécessite davantage de configuration. Le choix
Render n'ajoute aucune base ni migration ; la base SQLite intégrée à l'image
est donc réinitialisée lors du remplacement du conteneur.

Éléments préparés localement :

- paramètres Django de production alimentés par variables d'environnement ;
- WhiteNoise pour les fichiers statiques et Gunicorn pour le serveur WSGI ;
- image Docker Python 3.8 exécutée par un utilisateur non privilégié ;
- démarrage avec migrations existantes et remplacement obligatoire du mot de
  passe administrateur via `DJANGO_ADMIN_PASSWORD` ;
- workflow GitHub Actions : qualité sur toutes les branches, construction et
  publication Docker puis déploiement uniquement sur `master` ;
- tags Docker `latest` et hash exact du commit, ce dernier étant aussi injecté
  dans `SENTRY_RELEASE` ;
- documentation des secrets, variables, contrôles et retour arrière.

Validation locale déjà obtenue : 18 tests, couverture 88 %, Flake8, contrôles
Django et migrations, collecte des fichiers statiques, validation syntaxique
du workflow, construction Docker, exécution des migrations dans le conteneur,
et réponses HTTP 200 pour l'accueil, les locations, l'administration et la
feuille de style. Le contrôle Django de déploiement conserve volontairement
les avertissements HSTS `includeSubDomains` et `preload`, qui ne doivent pas
être activés sans maîtrise durable du domaine.

Étapes externes réalisées : dépôt Docker Hub et jeton, secrets GitHub, service
Render et variables de production, publication de l'image, déploiement sur
Render, import des données locales vers PostgreSQL et vérification de l'URL
publique, des fichiers statiques et de Sentry en environnement `production`.
Ne pas committer la modification locale de `oc-lettings-site.sqlite3` ni les
fichiers générés dans `staticfiles/`.

## Évolution de la base de production

Après échange avec le mentor, SQLite reste réservé au développement local.
La production doit utiliser PostgreSQL comme SGBD séparé et persistant.

Le code sélectionne SQLite par défaut en local et PostgreSQL lorsque
`DJANGO_DEBUG=False`, avec possibilité de forcer le moteur par
`DJANGO_DATABASE_ENGINE`. Les paramètres PostgreSQL sont fournis par
`POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`,
`POSTGRES_PORT` et `POSTGRES_SSLMODE`.

Le fichier SQLite n'est plus copié dans l'image Docker. Le conteneur applique
les migrations existantes à la base PostgreSQL au démarrage. La création de la
base PostgreSQL chez l'hébergeur et la récupération de ses paramètres de
connexion restent une étape manuelle à réaliser par l'utilisateur.

Validation de cette adaptation : SQLite local, tests et couverture restent
opérationnels ; le mode `DJANGO_DEBUG=False` exige bien les paramètres
PostgreSQL ; avec une configuration PostgreSQL complète, `manage.py check`
réussit sans connexion distante. Aucun service PostgreSQL n'a été créé et
aucun secret réel n'a été utilisé.

Correctif Render : PostgreSQL doit ouvrir chaque session avec le fuseau `UTC`
pour être compatible avec `USE_TZ=True` et Django 3.0. L'option de connexion
`-c timezone=UTC` est donc appliquée uniquement au moteur PostgreSQL ; SQLite
local n'est pas modifié.

Compatibilité Django/PostgreSQL : Django 3.0 utilise `utc_tzinfo_factory`, qui
est incompatible avec la version 2.9 de psycopg2 dans ce déploiement. La
dépendance est donc fixée à `psycopg2-binary==2.8.6`, puis l'image Docker doit
être reconstruite avant le redéploiement Render.
