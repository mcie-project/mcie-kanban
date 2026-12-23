# Historique des versions

## 1.0.0

- Dépôt au format de MCIE Mail : documentation au format MCIE Mail (9 guides, manuels, annexe d'installation et de mise à jour, guide complet, rapport de projet), installation sans questions de l'ISO (`iso/reponses.cfg`), script de fabrication de l'ISO en une commande, historique des problèmes rencontrés ([CORRECTIFS.md](CORRECTIFS.md)).
Première version de MCIE Kanban.

- **Tableau kanban** : colonnes avec limite de travail en cours, couloirs, glisser-déposer, ajout rapide, filtre.
- **Tâches** : responsable, priorité, couleur, catégorie, étiquettes, échéance, temps estimé et passé, sous-tâches avec chronomètre, commentaires avec @mention, documents, liens entre tâches, répétition.
- **Vues** : tableau, liste, calendrier, diagramme de Gantt.
- **Recherche** par mots-clés : `responsable:moi echeance:retard couleur:rouge`.
- **Automatismes** : attribuer, colorer, classer ou fermer une tâche selon la colonne.
- **Analyses** : répartition, flux cumulé, avancement, délais de réalisation, temps passé.
- **Droits par projet** : gérant, membre, lecteur ; personnes ou groupes ; lien public en lecture seule.
- Import et export CSV, API avec jetons, LDAP Synology, OpenLDAP, Active Directory, courriel.
