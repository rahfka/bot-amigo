# Amigo-Mesure — résumé

Tirages analysés : **1974**
- Uniformité des 28 numéros : chi² = 29.31, p = 0.346 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.682 contre 4.714 attendue (p = 0.520) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.172 contre 5.143 attendu (p = 0.445) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1973 | 31.8% (théorie 32.8%) | -925 € | -23.4% (théorie -33.0%) | non |
| chauds_100 | 1973 | 32.3% (théorie 32.8%) | -1294 € | -32.8% (théorie -33.0%) | non |
| froids_100 | 1973 | 32.6% (théorie 32.8%) | -1163 € | -29.5% (théorie -33.0%) | non |
| suites | 1973 | 32.6% (théorie 32.8%) | -1526 € | -38.7% (théorie -33.0%) | non |
| repetes_bleus | 1973 | 33.4% (théorie 32.8%) | -1438 € | -36.4% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
