---
numero: 1
titre: Installation
sous: Configuration requise, installation sur une Debian 13 existante ou par l'ISO, certificat, mise à jour, désinstallation
image: artwork/splash-1024x768.png
---
# Installation

Trois façons d'installer MCIE Kanban :

| Méthode | Pour qui | Guide |
|---|---|---|
| **ISO** `mcie-kanban-1.0.0-debian-13-amd64-netinst.iso` | une machine neuve, physique ou virtuelle | ce guide, puis « Mise en service » |
| **zip** `mcie-kanban-1.0.0-debian13.zip` sur une Debian 13 déjà installée | un serveur existant | ce guide |
| **MCIE Server 2** : Centre logiciel › *Applications MCIE* | un serveur MCIE Server | guide 13 de MCIE Server |

Le détail pas à pas, avec la mise à jour et le retour arrière, est dans l'annexe « Guide d'installation et de mise à jour ».

## 1. Configuration requise

| | Conseillé |
|---|---|
| Système | Debian 13, 64 bits, sur une machine virtuelle ou physique |
| Processeur | 1 cœur |
| Mémoire | 1 Go |
| Disque | 10 Go, selon les documents |
| Ports | Le portail (10960/TCP, HTTPS) reste sur le réseau local ou derrière un VPN. |

## 2. Installation

### Sur une Debian 13 existante

```
unzip mcie-kanban-1.0.0-debian13.zip
cd mcie-kanban-1.0.0
sudo sh install.sh --organisation "Martins & Cie"
```

Le script demande le mot de passe de l'administrateur (12 caractères minimum, sans le mot « admin »). À la fin, il affiche l'adresse du portail : `https://IP:10960`.

| Option | Effet |
|---|---|
| `--organisation "Nom"` | nom affiché dans le portail et les courriels |
| `--demo` | ajoute des données fictives (base vide seulement) |
| `--port 10960` | autre port |
| `--http` | sans TLS, à l'écoute sur 127.0.0.1 seulement, derrière un proxy inverse |
| `-y` et `--password-stdin` | installation automatisée |

### Avec l'ISO

L'ISO installe Debian 13 puis MCIE Kanban. Copiez-la sur une clé USB (Rufus en mode DD, balenaEtcher, Ventoy) ou attachez-la à une machine virtuelle.

1. **Clavier et réseau** : l'adresse IP fixe, le masque, la passerelle et le DNS sont demandés.
2. **Disque et mots de passe** : questions habituelles de Debian.
3. **Premier démarrage** : un assistant vérifie le clavier et le réseau, demande le nom de l'organisation et le mot de passe du portail, puis installe tout.

Journal de l'assistant : `sudo tail -f /var/log/mcie-kanban-install.log`.

### Le certificat

Le certificat est créé sur votre serveur : le navigateur affiche un avertissement à la première visite. Pour le supprimer, installez un certificat reconnu :

```
sudo mcie-kanban-certificat /etc/letsencrypt/live/NOM/fullchain.pem /etc/letsencrypt/live/NOM/privkey.pem
```

Avec Certbot, faites-le à chaque renouvellement en créant `/etc/letsencrypt/renewal-hooks/deploy/mcie-kanban.sh` (à rendre exécutable) :

```
#!/bin/sh
mcie-kanban-certificat "$RENEWED_LINEAGE/fullchain.pem" "$RENEWED_LINEAGE/privkey.pem"
```

### Mettre à jour

Décompressez la nouvelle version et relancez `sudo sh install.sh`. Une sauvegarde est faite avant ; les réglages, les comptes et les données sont conservés.

## 3. Désinstaller

```
sudo mcie-kanban-sauvegarde        # et copiez l'archive ailleurs
sudo systemctl disable --now mcie-kanban
sudo rm -rf /opt/mcie-kanban /etc/mcie-kanban /etc/systemd/system/mcie-kanban.service /usr/local/sbin/mcie-kanban-*
```

Les données restent dans `/var/lib/mcie-kanban` tant que vous ne supprimez pas ce dossier.
