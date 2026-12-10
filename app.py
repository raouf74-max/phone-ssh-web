import os

from flask import Flask, render_template, request

from ssh_tool import ssh_connect

app = Flask(__name__)

HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "8080"))
SSH_KEY_FILE = os.environ.get("SSH_KEY_FILE", "")
SSH_PASSWORD = os.environ.get("SSH_PASSWORD", "")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ssh", methods=["POST"])
def ssh():
    host = request.form.get("host", "").strip()
    user = request.form.get("user", "").strip()
    cmd = request.form.get("cmd", "").strip()
    if not host or not user or not cmd:
        return render_template("index.html", output=None, error="Hôte, utilisateur et commande sont requis."), 400
    if len(cmd) > 500:
        return render_template("index.html", output=None, error="Commande trop longue (500 caractères max)."), 400
    try:
        output = ssh_connect(host, user, cmd, password=SSH_PASSWORD, key_file=SSH_KEY_FILE)
        return render_template("index.html", output=output)
    except Exception as e:
        return render_template("index.html", output=None, error=f"Erreur : {e}"), 500


if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=False)
