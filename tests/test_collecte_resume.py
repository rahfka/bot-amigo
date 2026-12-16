"""Tests du bloc collecte du résumé (affichage brainbot)."""

from amigo.run import construire_resume


def _tirage(date: str, numero: int) -> dict:
    return {
        "date": date,
        "numero": numero,
        "bleus": [1, 2, 3, 4, 5, 6, 7],
        "jaunes": [8, 9, 10, 11, 12],
    }


def test_collecte():
    tirages = [_tirage("2026-12-15", 1), _tirage("2026-12-16", 1), _tirage("2026-12-16", 2)]
    resume = construire_resume(tirages)
    c = resume["collecte"]
    assert c["nb_tirages"] == 3
    assert c["dernier_jour"] == "2026-12-16"
    assert c["tirages_dernier_jour"] == 2
    assert c["jours_couverts"] == 2
