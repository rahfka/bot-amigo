

def test_choix_papier_grilles_valides_et_stables():
    tirages = [
        {"date": "2026-12-16", "numero": i, "bleus": [1, 2, 3, 4, 5, 6, 7], "jaunes": [8, 9, 10, 11, 12]}
        for i in range(1, 6)
    ]
    choix = simulator.choix_papier(tirages)
    assert set(choix) == set(simulator.STRATEGIES)
    for c in choix.values():
        assert len(c["grille"]) == 7 and len(set(c["grille"])) == 7
        assert all(1 <= n <= 28 for n in c["grille"])
    assert simulator.choix_papier(tirages) == choix  # stable sans nouveau tirage
    assert simulator.choix_papier([]) == {}
