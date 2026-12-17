# Amigo-Mesure — résumé

Tirages analysés : **1962**
- Uniformité des 28 numéros : chi² = 29.26, p = 0.348 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.681 contre 4.714 attendue (p = 0.490) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.17 contre 5.143 attendu (p = 0.603) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1961 | 32.0% (théorie 32.8%) | -903 € | -23.0% (théorie -33.0%) | non |
| chauds_100 | 1961 | 32.4% (théorie 32.8%) | -1276 € | -32.5% (théorie -33.0%) | non |
| froids_100 | 1961 | 32.5% (théorie 32.8%) | -1157 € | -29.5% (théorie -33.0%) | non |
| suites | 1961 | 32.6% (théorie 32.8%) | -1513 € | -38.6% (théorie -33.0%) | non |
| repetes_bleus | 1961 | 33.2% (théorie 32.8%) | -1432 € | -36.5% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
