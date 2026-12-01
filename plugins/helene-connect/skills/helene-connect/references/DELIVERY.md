# Remise contrôlée de dossier.prepare

## Périmètre
Conserver le catalogue et la capsule fermée `supra-knowhow-transfer/v1` sans modification. La méthode retenue est `dossier.prepare` 1.0.0 avec `evidence.qualify` et `evidence.reconcile` 1.0.0. Les fiches restent des procédures consultatives. L'adaptateur local applique une procédure connue à un cas synthétique fixe ; il n'exécute aucun code contenu dans une capsule.

Pour ce récepteur borné, fixer `source: "supra-one"` et le `target` du produit destinataire configuré. Les échanges locaux historiques entre d’autres labels, notamment `jaime` vers `helene`, conservent leur contrat dans le module portable ; leur capsule n’est pas admise par ce récepteur de preuve.

## Canal et identité
Utiliser seulement les outils réellement exposés et autorisés du destinataire. Les versions interactives peuvent exposer `jaime_leer_saber_comun`, `jaime_operar_saber_comun`, `helene_lire_savoir_commun` et `helene_operer_savoir_commun` selon le produit connecté. Leur présence doit être constatée dans la session ; ces outils ne sont pas fournis par le paquet portable. Le service destinataire utilise l'identité de la session fournie par la plateforme. Les identifiants sont propres à chaque Site : ne pas les joindre entre Sites ni les assimiler à une personne sur la seule base d'un nom.

Le compte qui importe est authentifié. Le label de produit source dans la capsule n'est pas une signature ni une identité de service authentifiée. Une remise dans deux Sites du même propriétaire ne prouve pas une circulation entre les comptes personnels de deux personnes. Ne pas étendre les accès et ne pas rattacher le registre complet SUPRA à un destinataire pour obtenir ces fonctions.

La version portable de HÉLÈNE CONNECT ne reçoit aucune connexion supplémentaire par ce document. Si aucun outil récepteur autorisé n'est exposé dans son hôte, conserver la procédure locale et signaler l'absence du transport. La compatibilité documentaire GPT/Claude ne prouve pas une exécution sur un hôte non testé.

## Préparer et remettre
1. Lire le catalogue réel. Réutiliser l'export existant `supra_exporter_savoir_commun` lorsqu'il est autorisé, ou le script local `savoir_commun.py`. Sélectionner uniquement `dossier.prepare`. Ne pas retoucher le contenu retourné.
2. Pour deux produits destinataires, exporter séparément pour chaque `target` : ce champ participe à l'empreinte. Fixer la version, l'empreinte du catalogue et celle de la capsule.
3. Préparer une enveloppe distincte `supra-knowledge-delivery-envelope/v1` contenant seulement `schema, deliveryId, recipientSpace, methodId, methodVersion, catalogueVersion, catalogueSha256, capsuleSha256, capsule`. La capsule imbriquée reste exactement celle de l'export. Résoudre `recipientSpace` depuis le service destinataire autorisé ; ne jamais inventer un identifiant.
4. Lire le récepteur avant toute mutation : reprendre sa révision et ses reçus. Utiliser un identifiant de livraison stable pour tout le parcours et les reprises.
5. Appeler séparément `receive`, `validate`, puis `adopt` lorsque le mandat applicable autorise l'adoption. La réception et la conformité ne sont pas cette autorisation. L'adoption de ce lot porte uniquement sur le consommateur synthétique borné.
6. Appeler `use` seulement pour le cas synthétique fourni par le service, puis relire le reçu, sa version, le consommateur et l'empreinte du résultat. Aucune donnée libre de dossier ne fait partie de cette requête.
7. Pour la qualification du retour, appeler `rollback` puis relire. Si aucune méthode n'était adoptée au départ, décrire un retour à cet état initial sans méthode adoptée ; ne pas annoncer une ancienne version restaurée.

La requête a le schéma `supra-knowledge-delivery-request/v1`. `receive` prend `expectedRevision` et `envelope`. Les étapes suivantes prennent `deliveryId` et `expectedRevision`. Les outils de lecture ne modifient rien. Vérifier le schéma réellement exposé avant l'appel.

## Échecs et preuves
Conserver séparément routage, réception, validation, adoption, usage et retour. Un export CANDIDATE ou un routage ROUTED n'atteste pas la réception. Une empreinte valide n'authentifie pas le produit source.

Un contenu changé, une méthode hors catalogue ou une version incompatible doivent être refusés sans déplacer l'adoption existante. Réutiliser le reçu existant lors d'une remise répétée ; ne pas créer une nouvelle livraison pour contourner un conflit. L'état est protégé par révision et écriture conditionnelle.

En cas d'issue incertaine, relire avec l'outil de réconciliation avant toute autre action. Une lecture d'absence ne prouve pas l'échec d'une écriture encore en cours. Aucun renvoi, changement d'identifiant ou usage externe automatique ne découle de cette incertitude.

Les reçus restent dans l'espace du compte actuel. Ne pas insérer de conversation, cas, contact, préférence, référence privée, secret ou identité personnelle dans la capsule. Aucune collecte de dossiers, aucun entraînement de modèle, aucune communication autonome permanente et aucun droit natif ne sont ajoutés. La coordination et les travaux natifs restent chez leurs propriétaires autorisés existants.

