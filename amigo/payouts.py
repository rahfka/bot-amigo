"""Tableau des gains Amigo — règlement FDJ applicable au 31 mars 2025.

Source officielle : « Règlement du jeu de la Française des jeux dénommé Amigo »
(applicable à compter du 31 mars 2025), tableau des lots de l'article 6 :
https://cdn-media.fdj.fr/static/contrib/files/pdf/2025-03-amigo.pdf

Le tableau ci-dessous donne, pour une mise de 2 €, le gain selon le nombre de
numéros bleus et jaunes trouvés parmi les 7 numéros joués. Pour 4, 6 ou 8 €,
le gain est multiplié par 2, 3 ou 4. Moins de 4 bons numéros au total : 0 €.

Note : les animations « Rang 1 x 2 » (gain du 1er rang doublé certains
tirages) ne sont pas modélisées. L'espérance du tableau de base est de
67,03 % des mises reversées (vérifiée par test) ; la FDJ annonce 67,55 % en
incluant ces animations. Dans les deux cas, l'espérance reste négative
d'environ un tiers des mises.
"""

# (bleus trouvés, jaunes trouvés) -> gain en euros pour une mise de 2 €
GAINS_2_EUR = {
    (7, 0): 25000,
    (6, 1): 500,
    (5, 2): 120,
    (4, 3): 100,
    (3, 4): 100,
    (2, 5): 100,
    (6, 0): 250,
    (5, 1): 55,
    (4, 2): 20,
    (3, 3): 15,
    (2, 4): 15,
    (1, 5): 15,
    (5, 0): 50,
    (4, 1): 8,
    (3, 2): 3,
    (2, 3): 3,
    (1, 4): 3,
    (0, 5): 3,
    (4, 0): 5,
    (3, 1): 2,
    (2, 2): 2,
    (1, 3): 2,
    (0, 4): 2,
}

MISES_AUTORISEES = (2, 4, 6, 8)


def gain(picks, blues, yellows, mise=2):
    """Gain en euros d'une grille de 7 numéros face à un tirage.

    picks : les 7 numéros joués (1..28)
    blues : les 7 numéros bleus du tirage
    yellows : les 5 numéros jaunes du tirage
    mise : 2, 4, 6 ou 8 euros
    """
    if mise not in MISES_AUTORISEES:
        raise ValueError(f"mise non autorisée : {mise}")
    picks = set(picks)
    if len(picks) != 7 or not all(1 <= n <= 28 for n in picks):
        raise ValueError("une grille Amigo = 7 numéros distincts entre 1 et 28")
    b = len(picks & set(blues))
    y = len(picks & set(yellows))
    base = GAINS_2_EUR.get((b, y), 0)
    return base * (mise // 2)
