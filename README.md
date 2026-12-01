# NOVA ERA — plugins

HÉLÈNE CONNECT aide à organiser son quotidien, comprendre des documents, préparer des messages et comparer des options. Il utilise les outils autorisés de votre propre compte d’IA. Son nom ne suppose pas que vous vous appelez Hélène.

[Choisir votre plateforme et commencer](https://nova-era-plugins.nicolas-alonsof84.chatgpt.site/helene/)

## HÉLÈNE CONNECT dans Claude

Dans votre compte Claude, ouvrez **Customize → Plugins → Add → Add marketplace**, puis ajoutez l’adresse de ce dépôt :

```text
https://github.com/Nicolason84/nova-era-plugins
```

Choisissez ensuite **HÉLÈNE CONNECT** et l’action d’ajout proposée par Claude. Le parcours dépend des fonctions de votre compte et des règles éventuelles de votre organisation. Il ne vous demande ni clé de l’auteur ni accès à son compte. Si l’entrée marketplace n’est pas disponible, la page de démarrage présente les possibilités réellement proposées ; un ZIP téléchargé ne signifie pas que le plugin est installé.

Une fois le plugin chargé, écrivez directement votre besoin, par exemple : « Aide-moi à organiser ma journée à partir de cette liste. » Les cinq compétences sont regroupées dans `plugins/helene-connect/skills/`.

## Votre contexte reste le vôtre

Ce dépôt contient des méthodes, des références et quatre calculateurs Python facultatifs. Il ne contient aucun compte préconnecté, jeton, historique personnel, accès à un poste privé, serveur MCP ou tâche permanente. Le contexte NOVA ERA embarqué est une présentation documentaire partagée et datée. Les documents et préférences que vous fournissez pendant l’utilisation restent régis par votre plateforme et les services que vous choisissez.

Les connexions, rappels, envois et sauvegardes demandent les outils disponibles dans votre propre compte. Ajouter le plugin ne connecte aucun service et ne synchronise pas les comptes de deux personnes. Une demande de brouillon reste un brouillon ; une action n’est annoncée comme effectuée qu’après son résultat vérifié.

## Version et formats

La version **1.11.1** reprend les cinq compétences de la version 1.10.0, corrige une prescription contradictoire de langue et précise le contexte facultatif, le compte personnel, les autorisations et leur retrait. Les quatre scripts de calcul et de contrôle restent inchangés. Pour Claude, le parcours public est l’ajout de marketplace indiqué ci-dessus ; il ne nécessite pas de télécharger un ZIP.

La publication du dépôt, l’ajout dans un compte, le chargement du plugin et son utilisation sont des étapes distinctes. Les parcours ChatGPT et Gemini sont présentés sur la page de démarrage avec leur état réel. Aucune inscription dans un annuaire officiel ni installation dans le compte d’une autre personne n’est déduite de ce dépôt.

## Références de format

- [Marketplaces Claude](https://code.claude.com/docs/en/plugins/create-marketplace)
- [Structure des plugins Claude](https://claude.com/docs/plugins/build)


Le correctif 1.11.1 aligne la version indiquée par la compétence chargée et ses références courantes. Les dates et versions historiques restent identifiées comme telles.

## Gemini

Une adaptation conversationnelle partageable est disponible : [Hélène dans Gemini](https://gemini.google.com/customize/skills/d/1UrpcZpR782ObGJfsVAoiOT09mwtcEET6). Le [dossier Gemini](adapters/gemini/README.md) précise son périmètre et les limites de la recette. Utiliser son propre compte ; aucun ZIP ou long prompt à manipuler.
