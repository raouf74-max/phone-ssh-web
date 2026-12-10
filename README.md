# phone-ssh-web

Nouveau dépôt propre : interface web + fonction SSH standard.

- Interface Flask basique pour exécuter des commandes SSH.
- Fonction SSH qui se connecte et retourne la sortie.
- Pas d'exploitation, pas d'attaque WhatsApp, pas de zero-day.
- Pour usage éducatif / debug distant uniquement.

## Structure

```
├── app.py               # Application Flask
├── ssh_tool.py          # Connexion SSH (paramiko)
├── templates/index.html # Formulaire + affichage du résultat
└── requirements.txt
```

## Installation

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Puis ouvrir : http://127.0.0.1:8080

## Sécurité

- Le serveur écoute sur `127.0.0.1` par défaut (modifiable via `HOST`/`PORT`).
- La sortie de commande est affichée via Jinja avec échappement automatique (anti-XSS).
- Les identifiants SSH ne passent jamais par le formulaire : ils viennent de
  l'environnement du serveur (`SSH_KEY_FILE` pour une clé, ou `SSH_PASSWORD`).
- La politique d'hôte SSH est `WarningPolicy` : les clés d'hôte inconnues sont
  signalées sans être acceptées silencieusement.
- **Ne pas exposer cet outil sur Internet sans ajouter une authentification.**
