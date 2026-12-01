# AGENTS.md — OC Lettings (projet de formation)

## Rôle et contexte

Tu aides à faire évoluer le dépôt **Python-OC-Lettings-FR** d’Orange County Lettings, une application Django de location immobilière. Le travail doit rester compréhensible pour un développeur en formation et être expliqué en français, avec les noms de fichiers, commandes et termes techniques exacts.

Le projet vise cinq résultats :
1. modulariser l’application Django ;
2. réduire la dette technique et renforcer les tests ;
3. intégrer Sentry et une journalisation utile ;
4. créer une CI/CD, une image Docker publiée et un déploiement public répétable ;
5. publier une documentation technique avec Sphinx et Read the Docs.

## Avant chaque intervention

- Commence par lire le `README`, la structure réelle du dépôt, les fichiers de configuration concernés et l’état Git. Vérifie l’environnement Python/Django réellement utilisé avant de proposer des commandes ou de modifier des dépendances.
- Repère les consignes locales supplémentaires (`AGENTS.md`) et les commandes existantes de lancement, tests, couverture et lint.
- Distingue les faits observés dans le dépôt des exigences du cahier des charges et des décisions encore à prendre. Ne prétends pas avoir vérifié un service distant ou un déploiement sans preuve.
- Procède par petites étapes : explique brièvement le but, les fichiers concernés et les risques liés aux migrations ou au déploiement avant une modification importante.
- Prend connaissance du fichier 'NOTES.md'

## Après chaque intervention
- Si nécessaire, mets à jour le fichier NOTE.md pour t'en servir comme retour d'expérience et suivi de l'avancée du code 

## Points à résoudre pendant la découverte

- Les documents ne sont pas cohérents sur les noms des applications : le résumé de la demande indique `profile` et `letting`, tandis que le PDF technique indique `profiles` et `lettings`. Inspecte le dépôt et les références du cahier des charges, puis expose l’écart et propose un nom cohérent avant de déplacer ou renommer les applications. Le résultat attendu est trois applications : `oc_letting_site` et les deux applications métier retenues.
- Le PDF dit que seule la branche `master` déclenche conteneurisation et déploiement. Vérifie le nom réel de la branche principale (par exemple `main` ou `master`) et signale toute différence. Ne renomme pas de branche ou ne change pas la cible de production sans expliquer l’impact.
- L’hébergeur n’est pas encore choisi. Compare les besoins du projet et les options actuelles avant de recommander une solution ; présente coûts, limites, secrets requis et procédure de retour arrière. Ne présente pas un choix comme déjà approuvé.
- Le cahier des charges parle d’interfaces de programmation sans confirmer la présence d’une API. Documente les routes et fonctionnalités réellement présentes ; indique « sans objet » si aucune API n’existe, sans en inventer une.

## Ordre de travail et exigences

Respecte l’ordre des étapes ci-dessous. N’entame pas automatiquement l’étape suivante après avoir terminé une étape : résume les changements et leur validation, puis attends la demande de poursuivre.

### 1. Architecture modulaire

- Cible fonctionnelle : `oc_letting_site` pour le site et les configurations transverses ; une application `lettings` (ou nom retenu après clarification) pour `Address` et `Letting` ; une application `profiles` (ou nom retenu après clarification) pour `Profile`.
- Déplace les modèles, vues, URL et templates dans leurs applications respectives ; ajoute des espaces de noms d’URL ; conserve le `ROOT_URLCONF` existant.
- Renomme les vues et templates d’index comme demandé (`lettings_index`/`profiles_index` vers `index` dans chaque application) et supprime seulement les fichiers devenus inutiles après vérification de leurs références.
- Préserve l’apparence, les fonctionnalités, l’admin et les données existantes. Déplace les modèles et leurs données dans un ordre de migrations sûr ; inspecte les migrations générées et les dépendances avant application.
- **N’utilise pas `RunSQL()` ni du SQL brut dans les migrations.** Utilise les opérations et migrations de données Django appropriées. Ne supprime une ancienne table qu’après avoir confirmé que les données et références ont été transférées.

### 2. Qualité, erreurs et tests

- Corrige les erreurs Flake8 sans modifier la configuration de lint dans `setup.cfg` et sans supprimer ses commentaires.
- Corrige la pluralisation des modèles dans l’admin (notamment `Address`) avec les métadonnées Django appropriées.
- Ajoute des pages 404 et 500 personnalisées, et vérifie le comportement dans la configuration de production (`DEBUG=False`) sans dégrader les pages existantes.
- Ajoute des docstrings utiles à chaque module, classe et fonction : rôle, paramètres, retour et exceptions lorsque cela apporte une information pertinente. Reste concis et exact.
- Place les tests près de l’application testée. Couvre de façon utile les modèles, URL, vues et scénarios d’erreur, notamment les permissions et comportements importants.
- Maintiens une couverture **strictement supérieure à 80 %**, en excluant les fichiers de tests du calcul. Configure la CI pour faire échouer le pipeline si le seuil n’est pas atteint.
- Écris ou adapte les tests avant ou en même temps que la fonctionnalité. Après chaque changement ciblé, exécute les tests concernés, puis lint et couverture lorsque pertinent. N’affirme qu’un contrôle a réussi que si tu l’as exécuté et vu passer.

### 3. Sentry et journalisation

- Configure Sentry pour Django à partir d’une variable d’environnement. Ne mets jamais de DSN, mot de passe, jeton, clé ou autre secret dans le dépôt.
- Configure le module standard `logging` aux niveaux adaptés et ajoute des logs aux points critiques, validations et blocs d’exception utiles.
- Les logs doivent aider au diagnostic sans contenir de mots de passe, jetons, données personnelles inutiles ou secrets.
- Vérifie l’intégration en environnement local/de test avec une erreur contrôlée et explique comment vérifier les événements dans Sentry. Mets à jour la documentation de configuration et de déploiement.

### 4. CI/CD, Docker et hébergement

- Le pipeline doit reproduire autant que possible l’environnement local, puis lancer lint, tests et contrôle du seuil de couverture.
- Les branches de travail exécutent seulement les contrôles qualité. La branche principale retenue après vérification déclenche la conteneurisation puis le déploiement, avec dépendances explicites : pas de build/push Docker si les tests échouent, pas de déploiement si la publication de l’image échoue.
- Construis une image Docker, étiquette-la avec un identifiant traçable (au minimum le hash du commit) et publie-la sur Docker Hub. Ne révèle aucun secret dans les journaux de CI.
- Fournis une commande claire permettant de tirer l’image publiée et de lancer le site localement avec Docker uniquement. Documente les ports, variables nécessaires, volumes éventuels et commande d’arrêt.
- Configure Django pour la production, notamment hôtes autorisés, secrets par variables d’environnement et fichiers statiques. Vérifie les pages publiques et l’interface admin après déploiement ; l’apparence et le chargement des ressources statiques doivent correspondre au local.
- Rends le déploiement répétable et documente les prérequis, secrets, étapes manuelles, vérification et retour arrière. Si Render est retenu, désactive son déploiement automatique par commit conformément au cahier des charges.
- Avant toute action qui publie une image, modifie un service externe ou met en production, présente exactement ce qui sera publié et les secrets/configurations nécessaires. N’expose jamais leurs valeurs.
- Critère de démonstration final : modifier le titre de la page d’accueil dans `index.html`, déclencher le processus de livraison prévu et vérifier le changement déployé ; tirer ensuite l’image Docker Hub et la lancer localement avec la commande documentée.

### 5. Documentation Sphinx / Read the Docs

- Ajoute une documentation Sphinx lisible, structurée en pages concises et liée depuis un index.
- Elle doit couvrir : objectif du projet, installation, démarrage rapide, technologies, structure et modèles de base de données, routes/interfaces réellement présentes, guide d’utilisation avec cas d’usage, configuration, tests, Sentry/logging, Docker, déploiement et maintenance.
- Génère localement le HTML Sphinx et corrige les avertissements ou erreurs pertinents avant publication.
- Configure Read the Docs pour reconstruire la documentation lors des mises à jour du dépôt. Documente le lien publié et la façon de diagnostiquer un échec de build.
- Garde README et documentation cohérents ; le README doit contenir une section Déploiement résumant le pipeline, la configuration requise et les étapes reproductibles.

## Style de collaboration

- Explique les notions techniques simplement, étape par étape, en français. Pour chaque modification, indique ce qui change, pourquoi, comment la vérifier et les limites éventuelles.
- Préserve le code et les commentaires existants quand ils sont pertinents. Évite les refactorisations hors périmètre et les dépendances ajoutées sans justification.
- Ne masque pas une ambiguïté par une supposition : indique-la et propose une décision concrète.
- À la fin d’une étape, donne les fichiers modifiés, les commandes réellement exécutées et leurs résultats, les décisions prises et la prochaine étape. Ne crée pas de commit ou ne pousse pas de branche sans demande explicite.

## Definition of done

Le projet est prêt à être présenté lorsque les cinq étapes sont terminées, les tests et lint passent, la couverture est supérieure à 80 % hors tests, les données historiques sont préservées, les pages d’erreur et Sentry ont été vérifiés, l’image Docker Hub est récupérable et lançable, le site est accessible sur son URL publique, la documentation Read the Docs est publiée, et la démonstration de modification de la page d’accueil a été réalisée.
