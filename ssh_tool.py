import paramiko


def ssh_connect(host, user, cmd, password=None, key_file=None, port=22, timeout=15):
    """Connexion SSH standard : se connecte, exécute une commande et retourne la sortie.

    Avertissement : utilise des identifiants fournis par l'utilisateur.
    Nécessite une clé SSH ou un mot de passe configuré côté serveur.
    """
    client = paramiko.SSHClient()
    client.load_system_host_keys()
    client.set_missing_host_key_policy(paramiko.WarningPolicy())
    client.connect(
        host,
        port=port,
        username=user,
        password=password or None,
        key_filename=key_file or None,
        timeout=timeout,
    )
    try:
        stdin, stdout, stderr = client.exec_command(cmd, timeout=30)
        output = stdout.read().decode(errors="replace")
        errors = stderr.read().decode(errors="replace")
        if errors and not output:
            output = errors
    finally:
        client.close()
    return output.strip() or "Aucune sortie"
