# Amigo-Mesure — résumé

Tirages analysés : **1938**
- Uniformité des 28 numéros : chi² = 30.38, p = 0.297 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.685 contre 4.714 attendue (p = 0.564) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.177 contre 5.143 attendu (p = 0.586) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1937 | 32.1% (théorie 32.8%) | -865 € | -22.3% (théorie -33.0%) | non |
| chauds_100 | 1937 | 32.5% (théorie 32.8%) | -1240 € | -32.0% (théorie -33.0%) | non |
| froids_100 | 1937 | 32.3% (théorie 32.8%) | -1159 € | -29.9% (théorie -33.0%) | non |
| suites | 1937 | 32.8% (théorie 32.8%) | -1471 € | -38.0% (théorie -33.0%) | non |
| repetes_bleus | 1937 | 33.3% (théorie 32.8%) | -1401 € | -36.2% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
