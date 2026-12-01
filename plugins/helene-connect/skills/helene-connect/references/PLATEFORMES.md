# Utiliser les capacités réelles de l’hôte

Version 1.0.0 — documentation officielle revue le 21 novembre 2026. Cette référence décrit une méthode de travail portable ; sa présence ne prouve aucune installation, connexion, mémoire accessible ou interface testée sur un compte.

## Sommaire

- [Parcours de travail](#parcours-de-travail)
- [Mémoire native et confidentialité](#mémoire-native-et-confidentialité)
- [Raisonnement, preuves et coût](#raisonnement-preuves-et-coût)
- [UI portable et repli](#ui-portable-et-repli)
- [Documentation et observation](#documentation-et-observation)
- [Écran de présentation et téléphone](#écran-de-présentation-et-téléphone)
- [Sources primaires](#sources-primaires-revues-le-21-novembre-2026)

## Parcours de travail

Appliquer le parcours suivant à la demande concrète, en sautant les étapes inutiles.

1. **Retrouver le contexte natif pertinent.** Utiliser la conversation courante, les instructions et les mécanismes de continuité effectivement exposés par l’hôte dans le périmètre autorisé. Distinguer préférence rappelée, source lue, hypothèse et information absente. Ne pas parcourir des dossiers pour constituer une mémoire générale.
2. **Choisir les outils utiles.** Examiner les outils et skills réellement présents pour cette tâche. Lire leur contrat avant usage. Un nom dans cette référence, une capacité annoncée commercialement ou une connexion disponible sur une autre plateforme ne sont pas une capacité utilisable dans cette session.
3. **Produire et vérifier.** Effectuer le calcul ou l’opération avec un outil disponible lorsque le résultat en dépend. Conserver formule, unités, date et source utiles. Distinguer résultat calculé, résultat relu et comportement testé. Sans calculateur, présenter la formule et les inconnues ; ne pas annoncer un calcul exécuté.
4. **Présenter de manière actionnable lorsque cela aide.** Pour comparer ou explorer, employer l’interface native disponible : carte MCP Apps, graphique, Artifact, tableau ou fichier. Garder une réponse lisible et une prochaine action claire si aucune UI n’est disponible. Pour un fait simple, répondre directement. Une visualisation n’est pas une vérification des chiffres qu’elle présente.
5. **Sauvegarder dans le circuit autorisé.** Utiliser le lieu et l’outil de sauvegarde demandés ou déjà autorisés, puis contrôler le reçu ou relire le résultat. Préserver le brouillon et ses paragraphes. Distinguer texte affiché, export créé et version réellement conservée. Une référence de méthode ne crée aucune permission supplémentaire.
6. **Assurer le suivi demandé.** Pour un rappel ou une récurrence, utiliser uniquement un ordonnanceur réellement disponible et autorisé, puis vérifier sa confirmation. Sinon donner la prochaine étape manuelle et indiquer qu’aucun suivi automatique n’est actif. Ne pas promettre du travail en arrière-plan à partir d’une simple instruction.

Arrêter quand le résultat utile est suffisamment vérifié. Recommencer une lecture, un calcul ou un test seulement pour résoudre une incertitude concrète ; ne pas générer des boucles de vérification vides.

## Mémoire native et confidentialité

ChatGPT web/Work peut utiliser la mémoire du compte et de l’espace de travail selon les réglages. La mémoire locale de Codex est distincte. Les règles obligatoires doivent rester dans les instructions du projet et la documentation, sans dépendre d’un rappel de mémoire. Les Apps peuvent recevoir du contexte pertinent fourni par l’hôte ; cela n’établit pas un accès global du plugin à toutes les mémoires. [O1, O2]

Claude possède une mémoire de compte et de projets. Sa mémoire est partagée avec Cowork exécuté dans le cloud, pas avec les sessions Cowork locales. Un projet peut utiliser la mémoire du compte en plus de sa propre mémoire ; la séparation complète exige le réglage de projet approprié. Claude Code conserve ses propres instructions et notes de mémoire par dépôt, localement. [C1, C2]

**Le nom d’un plugin ne constitue pas une cloison de mémoire.** S’appuyer sur les séparations effectives de l’hôte et les droits du propriétaire. Utiliser localement un contexte autorisé n’autorise pas son export vers un autre plugin, hôte, compte, écran public ou catalogue de méthodes.

Ne synchroniser aucune conversation, préférence personnelle, source privée, pièce jointe, identifiant ou mémoire entre ChatGPT et Claude avec ce paquet. L’import/export natif de mémoire proposé par Claude reste une opération distincte, explicite, contrôlée par son utilisateur. [C3]

Le savoir commun embarqué contient huit procédures génériques. `COOPERATION.md` définit leur réception et leur adoption ; `SAVOIR_COMMUN.json` ne contient pas les données nécessaires à une tâche réelle. L’exécution d’une méthode reste dans l’espace autorisé du destinataire.

## Raisonnement, preuves et coût

Employer les fonctions de raisonnement de l’hôte réellement accessibles. Clarifier l’objectif, comparer les options utiles, vérifier les hypothèses qui changent la conclusion et rendre les preuves contrôlables. Exposer les étapes de calcul, les critères de décision et les limites nécessaires à l’utilisateur ; ne pas réclamer de raisonnement interne caché.

Les réglages de modèle, d’effort et de thinking appartiennent à l’hôte. Claude permet plusieurs niveaux d’effort selon le modèle et le compte ; un effort supérieur augmente le délai et la consommation. Une instruction de skill ne prouve pas qu’un réglage a changé. [C4]

Ne pas lancer un second modèle, installer un service ou transmettre des données à un fournisseur pour « utiliser au maximum » les capacités. Lorsqu’un outil déjà autorisé est suffisant, l’utiliser. Si une opération nécessite un coût, une connexion ou une permission supplémentaire réellement absent du périmètre, expliquer ce besoin concret. Un abonnement de conversation ne prouve pas une autorisation ni un budget API.

## UI portable et repli

MCP Apps fournit une base commune d’interfaces HTML isolées, de ressources `ui://` et d’échanges `ui/*`. Dans un serveur existant qui le prend en charge, relier l’outil à `_meta.ui.resourceUri` et conserver un résultat utile sans rendu UI. Les extensions `window.openai` sont facultatives : détecter chaque fonction nécessaire, sans décider sur le nom supposé de l’hôte. [O3, O4, M1]

Après la connexion du pont MCP Apps, `getHostCapabilities()` annonce les fonctions du pont ; `getHostContext()` fournit notamment dimensions, thème et modes d’affichage disponibles. `callServerTool()` vise le serveur MCP d’origine, pas tous les outils ou toutes les mémoires de l’hôte. Enregistrer les gestionnaires avant `connect()`. Ne demander un mode plein écran que s’il est annoncé. [M2, M3]

Chez Claude, les cartes interactives sont disponibles sur plusieurs clients ; panneau latéral, sites intégrés et entrées épinglées restent soumis à des conditions de client, de déploiement et de distribution. Certaines fonctions exigent un serveur distant et une inscription Verified. Ces adaptations n’en créent aucun. [C5, C6]

| Besoin | Choix quand disponible et pertinent | Repli utile |
| --- | --- | --- |
| Explorer, filtrer ou agir dans un outil connecté | UI MCP Apps existante et autorisée | Artifact interactif, fichier ou tableau lisible |
| Construire un résultat durable | Artifact ou fichier natif | Contenu structuré directement dans la conversation |
| Illustrer une explication ponctuelle | Visualisation native | Diagramme, tableau ou texte |
| Lire sur téléphone | Carte compacte, actions accessibles, détails dans un bloc | Résumé bref et détails à la demande |
| Contrôler une action | État reçu du serveur ou reçu de l’outil | État « non vérifié » explicite |

Un Artifact Claude peut être durable, modifiable et utiliser des connecteurs approuvés ; son stockage peut être personnel ou partagé. Vérifier la portée avant d’y mettre un contenu privé. Une visualisation native éphémère n’est pas automatiquement un Artifact conservé. Les capacités exactes évoluent avec le client et le compte. [C7, C8]

Préserver le brouillon pendant les changements de vue ; ne pas le diffuser pour simple affichage. Une UI ne doit pas rendre une action disponible si son outil ou son autorisation manque. Les règles de CSP, les permissions du connecteur et les validations serveur restent applicables.

## Documentation et observation

`HOST_CAPABILITIES.json` sépare deux axes :

- `documented.status` : `supported`, `conditional`, `unsupported` ou `unknown`, d’après les sources publiques datées ;
- `observed.status` : `not_checked`, `supported`, `unsupported` ou `error`, pour une observation réelle dans une session et une surface précises.

Toutes les observations distribuées dans ce lot sont `not_checked`, avec preuve et date nulles. Ne pas transformer une documentation, un exemple ou un test Python local en observation de Claude/ChatGPT. Une observation à une date et sur un client ne s’étend pas à tous les comptes ou appareils. Conserver les preuves d’une session dans le circuit privé autorisé, pas dans le catalogue public embarqué.

Si le pont ne peut pas annoncer une capacité, vérifier le contrat de l’outil réellement exposé ou traiter l’état comme inconnu. Une opération sans effet externe peut servir de contrôle si elle est nécessaire et autorisée. Un échec ne permet pas d’inventer une autre API. Ne pas ouvrir un accès à la mémoire pour compléter cette matrice.

### Sélecteur facultatif de parcours

`../scripts/host_capabilities.py` ne découvre rien. Il choisit des routes **proposées** à partir d’états fermés déclarés par l’appelant ; ces déclarations ne sont pas authentifiées par le module. Le résultat reste `PLAN_ONLY`, sans rendu, calcul, sauvegarde, suivi ni autorisation prouvés. La matrice documentaire n’est pas consultée pour promouvoir un état inconnu en disponibilité réelle.

Depuis le dossier de la compétence, lancer `python3 -I -B scripts/host_capabilities.py` avec un objet JSON sur stdin, sans argument :

```json
{"schema":"supra-host-route-request/v1","preferredOutput":"interactive","needsCalculation":true,"saveRequested":false,"followupRequested":false,"capabilities":{"mcpApps":"unknown","artifacts":"unsupported","fileOutput":"supported","calculation":"unknown"}}
```

`preferredOutput` vaut `text`, `interactive` ou `file`. Les indicateurs facultatifs sont de vrais booléens. Les capacités admises sont `nativeContext`, `calculation`, `mcpApps`, `artifacts`, `fileOutput`, `save`, `schedule` ; leurs états sont `supported`, `unsupported`, `unknown`, avec `unknown` par défaut. Taille maximale : 8 Kio. Les autres champs sont rejetés sans écho de contenu. La route interactive se replie dans l’ordre MCP Apps → Artifact → fichier → texte ; un calcul indisponible reste une formule non calculée. Sans Python, appliquer la même règle directement.

## Écran de présentation et téléphone

Une projection choisie par l’utilisateur peut montrer un contenu explicitement sélectionné. Le mode plein écran d’une UI ne constitue pas un appairage TV/téléphone. Le Remote Control de Claude Code permet de reprendre une session locale depuis le mobile ou le web ; il nécessite une session et un compte admissibles et l’ordinateur actif. Il n’est pas une télécommande universelle de télévision. [C9]

Ces paquets ne créent ni canal de projection, ni session d’appairage, ni serveur, ni suivi permanent. Une future vue TV et sa télécommande exigeraient un développement et une recette distincts ; exclure par défaut conversations, notifications et mémoires privées du contenu projeté.

## Sources primaires revues le 21 novembre 2026

- **O1** — OpenAI, [Memories](https://learn.chatgpt.com/docs/customization/memories).
- **O2** — OpenAI, [Connected apps in ChatGPT](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt).
- **O3** — OpenAI, [Add UI to your MCP server](https://developers.openai.com/plugins/build/chatgpt-ui).
- **O4** — OpenAI, [Plugins reference](https://developers.openai.com/plugins/reference).
- **O5** — OpenAI, [Plugins](https://learn.chatgpt.com/docs/plugins).
- **C1** — Anthropic, [Chat search and memory](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context).
- **C2** — Anthropic, [Claude Code memory](https://code.claude.com/docs/en/memory).
- **C3** — Anthropic, [Import and export memory](https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude).
- **C4** — Anthropic, [Model, effort and thinking](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings).
- **C5** — Anthropic, [Interactive connectors](https://support.claude.com/en/articles/13454812-use-interactive-connectors-in-claude).
- **C6** — Anthropic, [MCP Apps requirements](https://claude.com/docs/connectors/building/mcp-apps/getting-started).
- **C7** — Anthropic, [Artifacts](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them).
- **C8** — Anthropic, [Custom visuals](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork), article daté du 22 avril 2026 ; ses mentions du Cowork local ne décrivent pas à elles seules l’expérience unifiée récente.
- **C9** — Anthropic, [Claude Code Remote Control](https://code.claude.com/docs/en/remote-control).
- **C10** — Anthropic, [Plugin structure](https://claude.com/docs/plugins/build).
- **C11** — Anthropic, [Plugin support by platform](https://claude.com/docs/plugins/platform-support).
- **C12** — Anthropic, [Plugin installation and connectors](https://claude.com/docs/plugins/overview).
- **C13** — Anthropic, [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).
- **C14** — Anthropic, [Chat and Cowork unified](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude).
- **M1** — MCP, [MCP Apps SDK](https://apps.extensions.modelcontextprotocol.io/api/).
- **M2** — MCP, [App API](https://apps.extensions.modelcontextprotocol.io/api/classes/app.App.html).
- **M3** — MCP, [Host context](https://apps.extensions.modelcontextprotocol.io/api/interfaces/app.McpUiHostContext.html).
