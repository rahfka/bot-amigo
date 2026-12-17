# Amigo-Mesure — résumé

Tirages analysés : **1878**
- Uniformité des 28 numéros : chi² = 30.64, p = 0.286 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.683 contre 4.714 attendue (p = 0.519) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.167 contre 5.143 attendu (p = 0.828) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1877 | 32.2% (théorie 32.8%) | -803 € | -21.4% (théorie -33.0%) | non |
| chauds_100 | 1877 | 32.7% (théorie 32.8%) | -1213 € | -32.3% (théorie -33.0%) | non |
| froids_100 | 1877 | 31.9% (théorie 32.8%) | -1124 € | -29.9% (théorie -33.0%) | non |
| suites | 1877 | 32.7% (théorie 32.8%) | -1422 € | -37.9% (théorie -33.0%) | non |
| repetes_bleus | 1877 | 33.1% (théorie 32.8%) | -1346 € | -35.9% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
