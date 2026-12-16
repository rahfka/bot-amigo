"""Rapport à brainbot, sur le même modèle que les autres satellites.

Variables d'environnement attendues :
- BRAINBOT_URL : adresse du hub (ex. https://…onrender.com), sans chemin.
- ORCHESTRATOR_SECRET : le secret partagé avec brainbot.

Si l'une des deux est absente, on journalise et on passe : jamais d'envoi
sans secret, jamais de secret dans l'URL. Un échec réseau ne fait pas
échouer la collecte (le journal et le résumé restent la source de vérité).
"""

import json
import os
import urllib.request


def envoyer_rapport(resume, url=None, secret=None, timeout=10, opener=None):
    url = (url if url is not None else os.environ.get("BRAINBOT_URL", "")).rstrip("/")
    secret = secret if secret is not None else os.environ.get("ORCHESTRATOR_SECRET", "")
    if not url or not secret:
        print("[brainbot] BRAINBOT_URL ou ORCHESTRATOR_SECRET absent : rapport ignoré.")
        return False
    payload = json.dumps({"bot": "bot-amigo", "rapport": resume}).encode("utf-8")
    req = urllib.request.Request(
        f"{url}/api/report",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {secret}",
            "X-Orchestrator-Secret": secret,
        },
        method="POST",
    )
    ouvrir = opener or urllib.request.urlopen
    try:
        with ouvrir(req, timeout=timeout) as resp:
            print(f"[brainbot] rapport envoyé, statut {resp.status}.")
            return True
    except Exception as e:
        print(f"[brainbot] échec d'envoi (collecte non affectée) : {e}")
        return False
