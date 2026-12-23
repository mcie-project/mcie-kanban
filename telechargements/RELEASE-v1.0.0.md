# MCIE Kanban 1.0.0 pour Debian 13

Première version : gestion de projets et de tâches par tableau kanban.

- **Tableau kanban** : colonnes avec limite de travail en cours, couloirs, glisser-déposer, ajout rapide, filtre.
- **Tâches** : responsable, priorité, couleur, catégorie, étiquettes, échéance, temps estimé et passé, sous-tâches avec chronomètre, commentaires avec @mention, documents, liens entre tâches, répétition.
- **Vues** : tableau, liste, calendrier, diagramme de Gantt.
- **Recherche** par mots-clés : `responsable:moi echeance:retard couleur:rouge`.
- **Automatismes** : attribuer, colorer, classer ou fermer une tâche selon la colonne.
- **Analyses** : répartition, flux cumulé, avancement, délais de réalisation, temps passé.
- **Droits par projet** : gérant, membre, lecteur ; personnes ou groupes ; lien public en lecture seule.
- Import et export CSV, API avec jetons, LDAP Synology, OpenLDAP, Active Directory, courriel.

## Installer

```
unzip mcie-kanban-1.0.0-debian13.zip && cd mcie-kanban-1.0.0 && sudo sh install.sh
```

Portail : `https://IP:10960`, utilisateur `admin`. Ajoutez `--demo` pour des données d'exemple. L'ISO installe Debian 13 et l'application en même temps.

## État des essais

portail, installation et mise à jour testés dans un environnement Debian 13 ; annuaire et courriel repris de MCIE ITSM, testés avec OpenLDAP et un serveur SMTP de laboratoire. Pas encore testé : Active Directory, LDAP Synology, utilisation à grande échelle.
