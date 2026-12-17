"""Simulateur papier : des stratégies fictives à 2 € face aux vrais tirages.

Aucun argent réel, aucune connexion à un compte FDJ. Chaque stratégie choisit
sa grille AVANT de voir le tirage (walk-forward : seuls les tirages passés
sont utilisés), puis est réglée avec le vrai tableau des gains.

Références théoriques : chance de gagner un lot 1/3,05 (≈ 32,75 %) et
retour moyen du tableau de base 67,03 % des mises, soit un ROI attendu de
-32,97 %. La FDJ annonce 67,55 % en incluant les animations « Rang 1 x 2 »,
non modélisées ici (voir payouts.py).
"""

import math
import random
from collections import Counter

from .payouts import gain

MISE_FICTIVE = 2
ROI_THEORIQUE = -0.3297
TAUX_GAIN_THEORIQUE = 1 / 3.0531


def _top7(compteur, inverse=False):
    numeros = sorted(range(1, 29), key=lambda k: ((-compteur.get(k, 0)) if not inverse else compteur.get(k, 0), k))
    return sorted(numeros[:7])


def strategie_hasard(historique, rng):
    return sorted(rng.sample(range(1, 29), 7))


def strategie_chauds(historique, rng):
    compteur = Counter()
    for t in historique[-100:]:
        compteur.update(t["bleus"] + t["jaunes"])
    return _top7(compteur)


def strategie_froids(historique, rng):
    compteur = Counter()
    for t in historique[-100:]:
        compteur.update(t["bleus"] + t["jaunes"])
    return _top7(compteur, inverse=True)


def strategie_suites(historique, rng):
    """7 numéros qui se suivent, départ tiré au hasard (graine fixe)."""
    depart = rng.randint(1, 28)
    return sorted(((depart + i - 1) % 28) + 1 for i in range(7))


def strategie_repetes_bleus(historique, rng):
    if not historique:
        return strategie_hasard(historique, rng)
    return sorted(historique[-1]["bleus"])


STRATEGIES = {
    "hasard": strategie_hasard,
    "chauds_100": strategie_chauds,
    "froids_100": strategie_froids,
    "suites": strategie_suites,
    "repetes_bleus": strategie_repetes_bleus,
}


def simuler(tirages, graine=20261216):
    """Joue chaque stratégie sur les tirages (triés). Retourne un dict par stratégie."""
    tirages = sorted(tirages, key=lambda t: (t["date"], t["numero"]))
    resultats = {}
    for nom, strategie in STRATEGIES.items():
        rng = random.Random(graine)
        nets = []
        gains = 0
        for i, t in enumerate(tirages):
            if i == 0:
                continue  # il faut au moins un tirage passé pour choisir
            grille = strategie(tirages[:i], rng)
            g = gain(grille, t["bleus"], t["jaunes"], MISE_FICTIVE)
            nets.append(g - MISE_FICTIVE)
            if g > 0:
                gains += 1
        n = len(nets)
        if n == 0:
            resultats[nom] = {"tirages_joues": 0}
            continue
        total_net = sum(nets)
        moyenne = total_net / n
        if n > 1:
            variance = sum((x - moyenne) ** 2 for x in nets) / (n - 1)
            marge = 1.96 * math.sqrt(variance / n)
        else:
            marge = float("inf")
        resultats[nom] = {
            "tirages_joues": n,
            "taux_gain": round(gains / n, 4),
            "taux_gain_theorique": round(TAUX_GAIN_THEORIQUE, 4),
            "net_papier_eur": total_net,
            "roi": round(total_net / (n * MISE_FICTIVE), 4),
            "roi_theorique": ROI_THEORIQUE,
            "ic95_net_par_tirage": [round(moyenne - marge, 3), round(moyenne + marge, 3)],
            "bat_le_hasard_ic95": (moyenne - marge) > 0,
        }
    return resultats


def choix_papier(tirages):
    """Grille que chaque stratégie jouerait au PROCHAIN tirage (papier).

    Purement descriptif : ces grilles servent à mesurer les stratégies,
    pas à jouer. L'espérance d'un ticket Amigo de 2 € est d'environ
    -0,66 € quelle que soit la grille (voir payouts.py).
    La graine dépend du nombre de tirages pour rester stable entre deux
    résumés sans nouveau tirage.
    """
    tirages = sorted(tirages, key=lambda t: (t["date"], t["numero"]))
    if not tirages:
        return {}
    choix = {}
    for nom, strategie in STRATEGIES.items():
        rng = random.Random(f"choix-{nom}-{len(tirages)}")
        choix[nom] = {"grille": strategie(tirages, rng)}
    return choix
