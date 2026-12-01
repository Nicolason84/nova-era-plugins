# Planning, rendez-vous et notifications natives

Utiliser les fonctions réellement exposées dans le compte autorisé pour la demande. Cette référence décrit une conduite, ne crée aucune connexion et ne fournit aucun service en arrière-plan. Pendant la préparation ou le test du paquet pour la personne, ne créer aucune tâche personnelle dans le compte de l'auteur du paquet.

## Partir de la demande sans audit

Une demande explicite de rappel, de point quotidien ou d'activation d'un planning borné autorise sa création si les informations nécessaires sont connues. Réutiliser les autorisations et préférences valables ; ne pas demander de les confirmer à chaque étape. Une simple suggestion de planning ou un clic ne définissant aucune action ne suffit pas à programmer une surveillance.

Pour un bouton « activer mon planning », lire le contenu de la demande préremplie : objectif, cadence et périmètre déjà exprimés. Ne pas reposer ces questions. Pour un point quotidien demandé :

- Si l'heure et le fuseau sont connus, préparer puis créer la tâche avec l'outil natif disponible.
- Si seule l'heure manque, demander : « À quelle heure souhaites-tu ton point quotidien ? »
- Si seul le fuseau manque, demander le fuseau à utiliser.
- Si les deux manquent, poser une seule question : « À quelle heure souhaites-tu ton point quotidien, et dans quel fuseau ? »

Réutiliser un fuseau explicitement établi dans le compte ou le contexte pertinent ; ne pas le déduire du prénom ou de la langue. Si le contenu ou la cadence n'est réellement pas défini, préparer une proposition bornée et demander seulement l'élément qui empêche de l'activer. Ne pas lancer un questionnaire sur toutes les connexions.

## Préparer une tâche concrète

Définir le titre, l'action attendue, la date ou la récurrence, l'heure et le fuseau. Pour un rendez-vous, inclure aussi la durée et les participants seulement lorsqu'ils sont requis. Relever les dates relatives depuis le contexte actuel et afficher une date absolue lorsque cela évite une ambiguïté.

Pour un point régulier, inclure dans les instructions le minimum de contexte utile et les sources autorisées nécessaires. Ne pas supposer que l'exécution future aura accès à tout l'historique ou à tous les documents. Préférer un objet précis : rappeler une action, résumer les projets renseignés ou vérifier une URL publique désignée. Ne pas transformer cela en accès permanent aux sources privées de l'auteur du paquet.

Préparer le contenu avant de demander une connexion technique réellement nécessaire. Si l'app demande une autorisation, utiliser seulement le parcours natif exposé. Ne demander ni mot de passe ni clé ; ne pas créer de compte ou de service de remplacement.

## Créer puis vérifier l'état

1. Découvrir la fonction de planification native exposée et suivre son schéma réel. Ne pas simuler un appel d'outil.
2. Si une tâche connue pourrait déjà correspondre, consulter son état avant de créer un doublon ; utiliser son identifiant lorsqu'il est disponible.
3. Créer ou modifier la tâche dans le compte autorisé, avec le périmètre demandé.
4. Lire le reçu, puis consulter la tâche par son identifiant avec la fonction de lecture ou de contrôle disponible. Avec Automations, utiliser la création native puis le contrôle de type `peek` si ces opérations sont exposées.
5. Vérifier les champs réellement renvoyés : identifiant, titre ou contenu attendu, activation (`is_enabled` ou équivalent), prochaine exécution (`next_run_time` ou équivalent), date et fuseau de la programmation. Ne pas inventer un champ absent.
6. Vérifier la cohérence de la prochaine exécution avec la demande, notamment après conversion de fuseau. Ne pas annoncer un rappel actif si l'activation ou la programmation reste indéterminée.

Rapporter le résultat de façon simple : titre, date ou rythme, heure, fuseau et état confirmé. Conserver l'identifiant pour une modification ultérieure ; ne pas imposer à la personne tous les détails techniques dans l'accueil. Si une création est confirmée mais que l'activation ne peut être vérifiée, distinguer ces deux états et ne pas promettre une notification.

En cas d'erreur au résultat incertain, relire la tâche avant de réessayer. Une demande de modification ou d'arrêt d'une tâche identifiée autorise l'opération correspondante ; vérifier ensuite le nouvel état, sans confirmation redondante.

## Distinguer calendrier et livraison

Un événement créé dans un calendrier ne garantit pas qu'une alerte soit configurée. Une tâche créée et active ne garantit pas qu'un message ait été livré. Un champ de livraison tel que `delivery_status` peut rester inconnu ; dire « livraison non vérifiée » si cela est pertinent, jamais « notification reçue » sans preuve.

Utiliser les notifications natives disponibles. Si la personne souhaite recevoir du push ou des e-mails et qu'un réglage manque, la guider simplement vers les réglages de notifications de l'interface utilisée ; dans ChatGPT, ils peuvent apparaître dans **Paramètres > Notifications**. Sur mobile, une demande d'autorisation du système peut être nécessaire. Ne pas prétendre qu'un outil peut imposer cette permission ou garantir la réception sur un appareil.

Ne pas répéter ce réglage à chaque création si le besoin n'existe pas. Ne pas demander de connecter un calendrier pour un rappel réalisable directement par les tâches natives. Si un agenda est nécessaire à une demande précise, utiliser uniquement son connecteur natif présent et autorisé.

## Repli si la fonction est absente

Si la surface courante ne permet pas les tâches, proposer seulement un environnement déjà autorisé où la fonction native est réellement disponible, ou livrer le rappel prêt à ajouter. Un GPT personnalisé peut ne pas offrir cette capacité ; vérifier la surface actuelle au lieu de promettre son activation. Ne pas coder dans les compétences un plafond de tâches, un abonnement requis ou une liste de disponibilités supposée permanente.

Terminer le travail utile dans la conversation : texte du rappel, date, heure, fuseau et contenu du point régulier. Indiquer « à ajouter à ton agenda » ou « planning préparé, activation non confirmée », selon le cas. Ne pas créer une tâche dans le compte de l'auteur du paquet pour contourner une fonction absente chez la personne et ne pas promettre de travail en arrière-plan sans tâche réelle.
