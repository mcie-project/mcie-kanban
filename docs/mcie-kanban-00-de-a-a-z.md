> **MCIE Kanban 1.0.0** · Guide 0 · 23 décembre 2026 · [PDF](pdf/mcie-kanban-00-de-a-a-z.pdf) · [HTML](html/mcie-kanban-00-de-a-a-z.html)

# MCIE Kanban de A à Z

**MCIE Kanban 1.0.0** : gestion de projets et de tâches par tableau kanban, pour **Debian 13 « trixie »**. Un portail web en français, en HTTPS sur le port **10960**, sans dépendance externe : Python 3, SQLite et systemd. Il s'installe par une ISO prête à l'emploi, par un zip sur une Debian 13 existante, ou depuis **MCIE Server 2**.

![MCIE Kanban](images/artwork/banner-1600x420.png)

## 1. Le parcours

| Étape | Quoi | Guide |
|---|---|---|
| 1 | Télécharger ou fabriquer l'ISO, la copier sur une clé USB | 6 |
| 2 | Installer : ISO, zip ou MCIE Server 2 | 1 |
| 3 | Premier démarrage, adresse fixe, mot de passe `admin` | 8 |
| 4 | Première connexion à `https://IP:10960` | 2 |
| 5 | Comptes, annuaire, courriel, double authentification | 4 |
| 6 | Utiliser l'application | guides suivants |
| 7 | Sauvegardes, mises à jour, supervision | 5 |
| 8 | En cas de problème | 7 |

## 2. Ce que fait MCIE Kanban

MCIE Kanban suit les projets et les tâches d'une équipe ou d'une classe sur un tableau à colonnes.

- **Tableau kanban** : colonnes avec limite de travail en cours, couloirs, glisser-déposer, ajout rapide, filtre.
- **Tâches** : responsable, priorité, couleur, catégorie, étiquettes, échéance, temps estimé et passé, sous-tâches avec chronomètre, commentaires avec @mention, documents, liens entre tâches, répétition.
- **Vues** : tableau, liste, calendrier, diagramme de Gantt.
- **Recherche** par mots-clés : `responsable:moi echeance:retard couleur:rouge`.
- **Automatismes** : attribuer, colorer, classer ou fermer une tâche selon la colonne.
- **Analyses** : répartition, flux cumulé, avancement, délais de réalisation, temps passé.
- **Droits par projet** : gérant, membre, lecteur ; personnes ou groupes ; lien public en lecture seule.
- Import et export CSV, API avec jetons, LDAP Synology, OpenLDAP, Active Directory, courriel.

L'application est écrite en Python 3 et enregistre ses données dans une base SQLite. C'est une **application originale** : elle reprend les grandes idées d'outils comme Kanboard, sans contenir de code de Kanboard, et n'est ni affiliée ni approuvée par ses auteurs.

### Ce que MCIE Kanban ne fait pas (version 1.0.0)

- import direct depuis Kanboard ou Trello : passez par un fichier CSV ;
- droits différents selon les colonnes ;
- greffons.

**État des essais** : portail, installation et mise à jour testés dans un environnement Debian 13 ; annuaire et courriel repris de MCIE ITSM, testés avec OpenLDAP et un serveur SMTP de laboratoire. Pas encore testé : Active Directory, LDAP Synology, utilisation à grande échelle.

## 3. Les règles d'or

> **Le portail reste sur le réseau local** (ou derrière un VPN). N'ouvrez jamais le port 10960 sur Internet sans protection.

> **Sauvegardez hors du serveur** : une copie quotidienne est faite sur place ; recopiez-la sur un NAS ou un disque externe.

> **Une mise à jour garde tout** : configuration, comptes et données ; une sauvegarde est faite juste avant.

## 4. Où trouver quoi

| Besoin | Où |
|---|---|
| Adresse du portail | `https://IP:10960` (affichée à la fin de l'installation) |
| Vérifier tout | `sudo mcie-kanban-diagnostic` |
| Sauvegarder / restaurer | `sudo mcie-kanban-sauvegarde` · `sudo mcie-kanban-restaurer ARCHIVE` |
| Configuration | `/etc/mcie-kanban/app.json` |
| Données | `/var/lib/mcie-kanban` |
| Journal du service | `sudo journalctl -u mcie-kanban` |
| Signaler un problème | https://github.com/mcie-project/mcie-kanban/issues |

## 5. Ports et sécurité

Le portail (10960/TCP, HTTPS) reste sur le réseau local ou derrière un VPN.

Mots de passe hachés (PBKDF2), double authentification, protection CSRF, service isolé sans droits.

## 6. Les guides

| N° | Guide | Contenu |
|---|---|---|
| 1 | Installation | Configuration requise, installation sur une Debian 13 existante ou par l'ISO, certificat, mise à jour, désinstallation |
| 2 | Premiers pas | Première connexion, écran d'accueil, menus et réglages de base |
| 3 | Utiliser MCIE Kanban au quotidien | Le tableau, Les tâches, Automatismes et analyses, Partager un projet |
| 4 | Administration, annuaires et sécurité | Comptes et annuaire |
| 5 | Exploitation au quotidien | Commandes, sauvegardes, mises à jour, journaux, supervision, intégration à MCIE Server 2 |
| 6 | Construction de l'ISO | Fabriquer, tester et publier l'ISO Debian 13 de MCIE Kanban |
| 7 | Guide des points critiques | Les blocages réellement rencontrés et les points à surveiller — symptôme, cause, solution |
| 8 | Mise en service | Du premier démarrage à la liste de contrôle finale |

Annexe : **Guide d'installation et de mise à jour**. Manuels : 1 — Installer et mettre en service ; 2 — MCIE Kanban ; 3 — Créer l'ISO.
