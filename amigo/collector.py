"""Collecteur des tirages Amigo sur les pages officielles FDJ.

Page d'une date : https://www.fdj.fr/jeux-de-tirage/amigo/resultats/<slug>
où <slug> ressemble à « lundi-14-decembre-2026 » (sans accents, jour sur
2 chiffres). La page contient tous les tirages du jour (001 à 250) sous la
forme « Tirage n°250 » suivi des 12 numéros : les 7 bleus puis les 5 jaunes.

Politesse : une seule requête par date et par exécution, User-Agent explicite,
timeout, un seul réessai après pause, et cache disque pour les dates passées
(leur contenu ne change plus). Le jour courant est toujours re-téléchargé.
"""

import json
import re
import time
import unicodedata
import urllib.request
from datetime import date, timedelta
from html import unescape
from pathlib import Path
from zoneinfo import ZoneInfo

BASE_URL = "https://www.fdj.fr/jeux-de-tirage/amigo/resultats"
USER_AGENT = "bot-amigo/1.0 (mesure statistique, 1 requete par jour et par execution)"
PARIS = ZoneInfo("Europe/Paris")

JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
MOIS = [
    "janvier", "fevrier", "mars", "avril", "mai", "juin",
    "juillet", "aout", "septembre", "octobre", "novembre", "decembre",
]


def slug_date(d: date) -> str:
    """2026-12-14 -> 'lundi-14-decembre-2026'."""
    return f"{JOURS[d.weekday()]}-{d.day:02d}-{MOIS[d.month - 1]}-{d.year}"


def url_date(d: date) -> str:
    return f"{BASE_URL}/{slug_date(d)}"


def aujourd_hui_paris() -> date:
    from datetime import datetime

    return datetime.now(PARIS).date()


def _texte_depuis_html(html: str) -> str:
    sans_scripts = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", html)
    texte = re.sub(r"(?s)<[^>]+>", " ", sans_scripts)
    return unescape(texte)


def parse_page(html: str, d: date):
    """Extrait les tirages d'une page FDJ. Retourne une liste de dicts triés.

    Chaque tirage : {"date": "AAAA-MM-JJ", "numero": int,
    "bleus": [7 nombres], "jaunes": [5 nombres]}.
    Un bloc illisible (pas exactement 12 nombres 1..28 distincts) est ignoré
    plutôt que de faire échouer toute la collecte.
    """
    texte = _texte_depuis_html(html)
    texte = unicodedata.normalize("NFC", texte)
    tirages = []
    for m in re.finditer(r"Tirage\s*n[°ºo]\s*(\d{1,3})", texte):
        numero = int(m.group(1))
        suite = texte[m.end(): m.end() + 400]
        nombres = [int(x) for x in re.findall(r"\b(\d{1,2})\b", suite)]
        # Ne garder que les nombres 1..28, dans l'ordre, sans doublon,
        # jusqu'à en avoir 12 (7 bleus puis 5 jaunes).
        retenus = []
        for n in nombres:
            if 1 <= n <= 28 and n not in retenus:
                retenus.append(n)
            if len(retenus) == 12:
                break
        if len(retenus) != 12:
            continue
        tirages.append({
            "date": d.isoformat(),
            "numero": numero,
            "bleus": retenus[:7],
            "jaunes": retenus[7:],
        })
    tirages.sort(key=lambda t: t["numero"])
    return tirages


def telecharger(url: str, timeout=20) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    derniere_erreur = None
    for tentative in range(2):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except Exception as e:  # réseau, HTTP, timeout : on réessaie une fois
            derniere_erreur = e
            if tentative == 0:
                time.sleep(5)
    raise derniere_erreur


def page_du_jour(d: date, cache_dir: Path, fetcher=telecharger) -> str:
    """HTML d'une date, depuis le cache si la date est passée."""
    cache = Path(cache_dir) / f"{d.isoformat()}.html"
    if d < aujourd_hui_paris() and cache.exists():
        return cache.read_text(encoding="utf-8")
    html = fetcher(url_date(d))
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(html, encoding="utf-8")
    return html


def charger_journal(chemin: Path):
    tirages = []
    if Path(chemin).exists():
        for ligne in Path(chemin).read_text(encoding="utf-8").splitlines():
            ligne = ligne.strip()
            if ligne:
                tirages.append(json.loads(ligne))
    return tirages


def ajouter_au_journal(chemin: Path, nouveaux):
    """Ajoute les tirages absents (clé date+numero). Retourne le nb ajouté."""
    chemin = Path(chemin)
    existants = {(t["date"], t["numero"]) for t in charger_journal(chemin)}
    a_ajouter = [t for t in nouveaux if (t["date"], t["numero"]) not in existants]
    if a_ajouter:
        chemin.parent.mkdir(parents=True, exist_ok=True)
        with chemin.open("a", encoding="utf-8") as f:
            for t in a_ajouter:
                f.write(json.dumps(t, ensure_ascii=False) + "\n")
    return len(a_ajouter)


def collecter(dates, journal: Path, cache_dir: Path, fetcher=telecharger, pause=2.0):
    """Collecte une liste de dates (une requête par date). Retourne le total ajouté."""
    total = 0
    for i, d in enumerate(dates):
        if i and pause:
            time.sleep(pause)
        html = page_du_jour(d, cache_dir, fetcher=fetcher)
        total += ajouter_au_journal(journal, parse_page(html, d))
    return total


def dates_backfill(nb_jours: int, fin: date = None):
    """Les nb_jours dernières dates incluses (aujourd'hui compris), plafonné à 30."""
    nb_jours = max(1, min(int(nb_jours), 30))
    fin = fin or aujourd_hui_paris()
    return [fin - timedelta(days=i) for i in range(nb_jours - 1, -1, -1)]
