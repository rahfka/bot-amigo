# Amigo-Mesure — résumé

Tirages analysés : **1971**
- Uniformité des 28 numéros : chi² = 29.68, p = 0.329 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.681 contre 4.714 attendue (p = 0.508) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.17 contre 5.143 attendu (p = 0.562) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1970 | 31.9% (théorie 32.8%) | -919 € | -23.3% (théorie -33.0%) | non |
| chauds_100 | 1970 | 32.4% (théorie 32.8%) | -1288 € | -32.7% (théorie -33.0%) | non |
| froids_100 | 1970 | 32.5% (théorie 32.8%) | -1164 € | -29.5% (théorie -33.0%) | non |
| suites | 1970 | 32.5% (théorie 32.8%) | -1527 € | -38.8% (théorie -33.0%) | non |
| repetes_bleus | 1970 | 33.3% (théorie 32.8%) | -1437 € | -36.5% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
