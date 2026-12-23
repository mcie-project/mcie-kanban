---
numero: 3
titre: Utiliser MCIE Kanban au quotidien
sous: Le tableau, Les tâches, Automatismes et analyses, Partager un projet
image: tache.png
---
# Utiliser MCIE Kanban au quotidien

## 1. Le tableau

- **Limite de travail en cours** : au-delà, la colonne passe en rouge.
- **Couloirs** : pour séparer des équipes ou des lots dans le même tableau.
- **Filtre** : le même langage que la recherche, ci-dessous.

| Recherche | Effet |
|---|---|
| `responsable:moi` | mes tâches |
| `echeance:retard` | en retard |
| `couleur:rouge etiquette:urgent` | plusieurs critères |
| `statut:ferme` | tâches terminées |

## 2. Les tâches

Une tâche a un responsable, une priorité, une échéance, un temps estimé et passé, des sous-tâches avec **chronomètre**, des documents, des liens (« bloque », « dépend de ») et des commentaires. Écrivez `@identifiant` pour prévenir quelqu'un.

![Tâche](images/tache.png)

## 3. Automatismes et analyses

**Réglages › Automatismes** : quand une tâche arrive dans une colonne, l'attribuer, la colorer, la classer ou la fermer.

**Analyses** : répartition, flux cumulé, avancement, délai moyen, temps passé par personne. Le diagramme de Gantt se lit à partir des dates de début et d'échéance.

## 4. Partager un projet

**Lien public** : une adresse en lecture seule, sans compte. Supprimez-la pour couper l'accès. Les commentaires et les documents n'y figurent pas.
