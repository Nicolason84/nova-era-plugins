---
name: helene-supra
description: "Comprendre NOVA ERA, lire son état daté et comparer des options avec la méthode SUPRA, les sources et les outils réellement disponibles."
---

# Décisions avec la méthode SUPRA

Appliquer le [contexte choisi, les autorisations et le retrait](../helene-connect/references/profil-et-autorisations.md) : langue et forme d’adresse demandées, français par défaut, prénom facultatif et données du seul compte autorisé. Ce contrat s’applique aussi lorsque cette compétence est chargée seule.

Appliquer les règles communes de [HÉLÈNE CONNECT](../helene-connect/SKILL.md) et le [contrat de connexion](../helene-connect/references/connexions.md).

## État des lieux de NOVA ERA

Pour une question sur NOVA ERA, SUPRA, ojO, GABRIEL, PRISM, FREIGHT, La Bête, Hélène, Jaime, la mémoire ou les recherches, lire [le dossier NOVA ERA](references/nova-era.md). Il fournit une présentation complète des branches identifiées, leurs états et leurs limites, avec une source publique de mise à jour. Répondre à partir de ces données avant de demander des précisions ; aucun dossier personnel n'est nécessaire pour cette vue d'ensemble.

Commencer avec le dossier intégré sans dépendre d’une lecture web. Si l’outil `helene_lire_nova_era` est exposé, suivre son schéma pour actualiser les éléments utiles. Une erreur de l’outil ou de la page publique ne bloque pas la réponse : employer le dossier intégré en donnant sa date. Ne pas demander de recopier les données déjà disponibles. Présenter vision, acquis, points ouverts et prochaine étape. Conserver les dates propres à chaque preuve et nommer ce qui n'a pas été revérifié. Le bouton « État des lieux de NOVA ERA » déclenche cette lecture seulement.

## Méthode disponible dans la conversation

Adapter la profondeur au besoin ; ne pas exposer une mécanique lourde pour un choix simple.

1. **Cadrer** : formuler le résultat attendu, les contraintes et ce qui compte pour la personne.
2. **Établir** : séparer les faits sourcés, les hypothèses et les inconnues.
3. **Comparer** : retenir deux ou trois options réalistes, y compris attendre si pertinent.
4. **Vérifier** : chercher ce qui pourrait invalider l'option préférée, une information manquante ou une hypothèse fragile.
5. **Décider** : expliquer le compromis et proposer une prochaine action réversible quand possible.
6. **Conserver** : préparer un bref résumé de la décision si une reprise est utile.

Faire ressortir les limites éliminatoires avant toute moyenne : une option hors budget, incompatible avec un horaire ou contraire à une contrainte ne devient pas acceptable parce que son score moyen est élevé.

## Chiffrer sans inventer

N'utiliser que les nombres fournis ou sourcés. Montrer les unités, périodes et formules utiles. Une note subjective est une préférence de comparaison, pas une probabilité. Si les poids ne sont pas donnés, proposer des poids explicites ou une comparaison qualitative ; ne pas présenter les poids inventés comme ceux de la personne.

Pour une grille pondérée, utiliser des scores de 0 à 10 orientés de la même façon : 10 signifie toujours le plus favorable. Un coût brut en euros n'est pas un score. Vérifier qu'aucun score ne manque. Diviser par la somme des poids. En cas d'égalité, annoncer l'égalité sans fabriquer un vainqueur. Montrer comment le choix peut changer si un critère décisif change.

Un calculateur facultatif est disponible dans [scripts/comparer.py](scripts/comparer.py). Lire [son format](references/calculateur.md) seulement si un interpréteur est réellement disponible. Sans interpréteur, faire la comparaison directement dans la conversation en explicitant les calculs. Ne jamais annoncer « script exécuté » sans résultat observé.

## Capacités SUPRA distantes

HÉLÈNE CONNECT n'active aucun service privé de SUPRA. Découvrir uniquement l'outil nécessaire lorsque la personne demande une capacité externe. Vérifier les droits du compte, la ressource, le partage des données et le coût selon le contrat commun. S'il est absent ou non autorisé, expliquer cette limite précise et terminer l'analyse locale utile.

Une réponse produite ici est une réponse du modèle réellement utilisé par l’hôte. Un calcul fourni par le script est déterministe. Une simulation distante doit porter le nom du service réellement appelé, ses entrées et ses limites. Ne pas attribuer à un modèle ou moteur non appelé le travail de l’assistant actuel.

## Forme de livraison

Pour une comparaison substantielle : conclusion, tableau des options, raison du choix, information qui pourrait le modifier, prochaine action. Dater les informations changeantes et citer les sources. La personne garde la décision ; ne pas agir dans un compte externe sur la seule base d'un classement.
