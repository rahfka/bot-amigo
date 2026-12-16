"""Tests statistiques : les tirages Amigo se comportent-ils comme du hasard ?

- Fréquences des 28 numéros + test du chi² d'uniformité.
- Distribution des paires de numéros voisins (ex. 12-13) comparée à la
  distribution exacte calculée par dénombrement.
- Répartition bleus/jaunes par numéro.
- Test « le tirage précédent prédit-il le suivant ? » via le recouvrement
  entre tirages consécutifs, comparé à la loi hypergéométrique exacte.

Aucune dépendance externe : la p-value du chi² utilise la fonction gamma
incomplète régularisée implémentée ici (série + fraction continue).
"""

import math
from collections import Counter

# ---------------------------------------------------------------- gamma / chi²

def _gammaincc(a, x):
    """Gamma incomplète régularisée supérieure Q(a, x) = Γ(a,x)/Γ(a)."""
    if x < 0 or a <= 0:
        raise ValueError("arguments invalides")
    if x == 0:
        return 1.0
    if x < a + 1.0:  # série pour P(a,x), puis Q = 1 - P
        ap, somme, delta = a, 1.0 / a, 1.0 / a
        for _ in range(1000):
            ap += 1
            delta *= x / ap
            somme += delta
            if abs(delta) < abs(somme) * 1e-15:
                break
        p = somme * math.exp(-x + a * math.log(x) - math.lgamma(a))
        return 1.0 - p
    # fraction continue pour Q(a,x) directement
    tiny = 1e-300
    b, c, d = x + 1.0 - a, 1.0 / tiny, 0.0
    d = 1.0 / b
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-15:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def chi2_pvalue(chi2, ddl):
    """P(Chi²_ddl >= chi2). Petit = écart difficile à expliquer par le hasard."""
    return _gammaincc(ddl / 2.0, chi2 / 2.0)


def chi2_uniforme(comptes):
    """Chi² d'uniformité sur une liste de comptes. Retourne (chi2, p)."""
    total = sum(comptes)
    if total == 0:
        return 0.0, 1.0
    attendu = total / len(comptes)
    chi2 = sum((c - attendu) ** 2 / attendu for c in comptes)
    return chi2, chi2_pvalue(chi2, len(comptes) - 1)


# ---------------------------------------------------------------- voisinages

def paires_voisines(numeros):
    """Nombre de paires (n, n+1) présentes dans l'ensemble des 12 numéros."""
    s = set(numeros)
    return sum(1 for n in range(1, 28) if n in s and (n + 1) in s)


def distribution_exacte_voisines(n_tires=12, univers=28):
    """Distribution exacte du nb de paires voisines, par programmation dynamique.

    Retourne {nb_paires: probabilité}. Pour 12 parmi 28 : moyenne 4,714,
    P(0 paire) ≈ 0,02 %, P(5 paires) ≈ 29,5 %.
    """
    # état : (dernier choisi ?, nb choisis, nb paires) -> nb de sous-ensembles
    dp = {(0, 0, 0): 1}
    for _ in range(univers):
        nouveau = {}
        for (prev, cnt, adj), v in dp.items():
            cle = (0, cnt, adj)
            nouveau[cle] = nouveau.get(cle, 0) + v
            if cnt < n_tires:
                cle2 = (1, cnt + 1, adj + (1 if prev else 0))
                nouveau[cle2] = nouveau.get(cle2, 0) + v
        dp = nouveau
    total = math.comb(univers, n_tires)
    dist = {}
    for (prev, cnt, adj), v in dp.items():
        if cnt == n_tires:
            dist[adj] = dist.get(adj, 0.0) + v / total
    return dist


# ---------------------------------------------------------------- recouvrement

def pmf_hypergeometrique(k, population=28, succes=12, tirages=12):
    """P(exactement k numéros communs entre deux tirages de 12 parmi 28)."""
    if k < 0 or k > min(succes, tirages) or tirages - k > population - succes:
        return 0.0
    return (
        math.comb(succes, k) * math.comb(population - succes, tirages - k)
        / math.comb(population, tirages)
    )


def chi2_contre_distribution(observes: Counter, pmf: dict, min_attendu=5.0):
    """Chi² d'adéquation en regroupant les cases d'attendu < min_attendu."""
    n = sum(observes.values())
    cases = []  # (observé, attendu)
    for k in sorted(pmf):
        cases.append((observes.get(k, 0), n * pmf[k]))
    # Regroupement glouton des petites cases avec la suivante.
    regroupees = []
    acc_o = acc_e = 0.0
    for o, e in cases:
        acc_o += o
        acc_e += e
        if acc_e >= min_attendu:
            regroupees.append((acc_o, acc_e))
            acc_o = acc_e = 0.0
    if acc_e > 0:
        if regroupees:
            o0, e0 = regroupees[-1]
            regroupees[-1] = (o0 + acc_o, e0 + acc_e)
        else:
            regroupees.append((acc_o, acc_e))
    if len(regroupees) < 2:
        return 0.0, 1.0, len(regroupees)
    chi2 = sum((o - e) ** 2 / e for o, e in regroupees)
    return chi2, chi2_pvalue(chi2, len(regroupees) - 1), len(regroupees)


# ---------------------------------------------------------------- synthèse

def analyser(tirages):
    """Résumé statistique complet d'une liste de tirages triés chronologiquement."""
    tirages = sorted(tirages, key=lambda t: (t["date"], t["numero"]))
    n = len(tirages)
    resultat = {"nb_tirages": n}
    if n == 0:
        return resultat

    comptes = Counter()
    comptes_bleus = Counter()
    comptes_jaunes = Counter()
    voisines_obs = Counter()
    for t in tirages:
        tous = t["bleus"] + t["jaunes"]
        comptes.update(tous)
        comptes_bleus.update(t["bleus"])
        comptes_jaunes.update(t["jaunes"])
        voisines_obs[paires_voisines(tous)] += 1

    freq = [comptes.get(k, 0) for k in range(1, 29)]
    chi2, p = chi2_uniforme(freq)
    resultat["frequences"] = {k: comptes.get(k, 0) for k in range(1, 29)}
    resultat["chi2_uniformite"] = {"chi2": round(chi2, 2), "p": p, "ddl": 27}

    chi2_b, p_b = chi2_uniforme([comptes_bleus.get(k, 0) for k in range(1, 29)])
    chi2_j, p_j = chi2_uniforme([comptes_jaunes.get(k, 0) for k in range(1, 29)])
    resultat["chi2_bleus"] = {"chi2": round(chi2_b, 2), "p": p_b, "ddl": 27}
    resultat["chi2_jaunes"] = {"chi2": round(chi2_j, 2), "p": p_j, "ddl": 27}

    exacte = distribution_exacte_voisines()
    chi2_v, p_v, _ = chi2_contre_distribution(voisines_obs, exacte)
    moyenne_obs = sum(k * v for k, v in voisines_obs.items()) / n
    resultat["voisines"] = {
        "moyenne_observee": round(moyenne_obs, 3),
        "moyenne_theorique": round(sum(k * v for k, v in exacte.items()), 3),
        "observees": {k: voisines_obs.get(k, 0) for k in sorted(exacte)},
        "theoriques_pct": {k: round(100 * v, 2) for k, v in sorted(exacte.items())},
        "chi2": round(chi2_v, 2),
        "p": p_v,
    }

    if n >= 2:
        recouvrements = Counter()
        for a, b in zip(tirages, tirages[1:]):
            recouvrements[len(set(a["bleus"] + a["jaunes"]) & set(b["bleus"] + b["jaunes"]))] += 1
        pmf = {k: pmf_hypergeometrique(k) for k in range(13)}
        chi2_r, p_r, _ = chi2_contre_distribution(recouvrements, pmf)
        moyenne_r = sum(k * v for k, v in recouvrements.items()) / (n - 1)
        resultat["tirage_precedent"] = {
            "recouvrement_moyen_observe": round(moyenne_r, 3),
            "recouvrement_moyen_theorique": round(12 * 12 / 28, 3),
            "chi2": round(chi2_r, 2),
            "p": p_r,
        }
    return resultat


def verdict(p, seuil=0.05):
    return "compatible avec le hasard" if p >= seuil else "écart à surveiller (p < 0,05)"
