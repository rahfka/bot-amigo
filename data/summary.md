# Amigo-Mesure — résumé

Tirages analysés : **1929**
- Uniformité des 28 numéros : chi² = 30.93, p = 0.274 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.683 contre 4.714 attendue (p = 0.557) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.176 contre 5.143 attendu (p = 0.603) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1928 | 32.0% (théorie 32.8%) | -875 € | -22.7% (théorie -33.0%) | non |
| chauds_100 | 1928 | 32.5% (théorie 32.8%) | -1276 € | -33.1% (théorie -33.0%) | non |
| froids_100 | 1928 | 32.2% (théorie 32.8%) | -1161 € | -30.1% (théorie -33.0%) | non |
| suites | 1928 | 32.8% (théorie 32.8%) | -1462 € | -37.9% (théorie -33.0%) | non |
| repetes_bleus | 1928 | 33.3% (théorie 32.8%) | -1391 € | -36.1% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
