> **MCIE Kanban 1.0.0** · Rapport de projet · 23 décembre 2026 · [PDF](pdf/mcie-kanban-rapport-projet.pdf) · [HTML](html/mcie-kanban-rapport-projet.html)

# Le projet MCIE Kanban

## Le but
Donner aux petites équipes, aux associations et aux classes de BTS un tableau kanban simple, en français, hébergé chez elles.

## Sa place dans la famille MCIE
| Projet | Rôle | Port |
|---|---|---|
| MCIE Server | serveur d'entreprise | 10990 |
| MCIE Mail | messagerie et webmail | 10999, 10445 |
| MCIE ITSM | assistance, parc et gestion | 10980 |
| MCIE Supervision | surveillance des serveurs et du réseau | 10970 |
| MCIE Kanban | gestion de projets | 10960 |
| MCIE Visio | visioconférence | 10950 |
| MCIE Cloud | fichiers, agendas et contacts | 10940 |
| MCIE Scolarité | emplois du temps, absences et notes | 10930 |

Chaque application a son port, son compte système et ses données : elles peuvent être installées sur le même serveur.

## Architecture
| Dossier | Rôle |
|---|---|
| `mcsocle/` | socle commun aux applications MCIE : base SQLite, comptes, LDAP / Active Directory, courriel, sauvegardes, serveur HTTPS |
| `appli/` | ce qui est propre à MCIE Kanban |
| `web/` | interface : `socle.js` (commun) et `app.js` (propre à l'application) |

`appli/api.py` contient les projets, les tâches et les analyses ; `appli/schema.py` les tables.

## Pistes pour la suite
- import direct depuis Kanboard et Trello ;
- dépendances visibles dans le diagramme de Gantt ;
- version pour Rocky Linux.
