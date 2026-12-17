# Amigo-Mesure — résumé

Tirages analysés : **1983**
- Uniformité des 28 numéros : chi² = 30.26, p = 0.302 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.681 contre 4.714 attendue (p = 0.538) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.171 contre 5.143 attendu (p = 0.485) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1982 | 31.8% (théorie 32.8%) | -939 € | -23.7% (théorie -33.0%) | non |
| chauds_100 | 1982 | 32.2% (théorie 32.8%) | -1310 € | -33.1% (théorie -33.0%) | non |
| froids_100 | 1982 | 32.5% (théorie 32.8%) | -1179 € | -29.7% (théorie -33.0%) | non |
| suites | 1982 | 32.6% (théorie 32.8%) | -1485 € | -37.5% (théorie -33.0%) | non |
| repetes_bleus | 1982 | 33.3% (théorie 32.8%) | -1452 € | -36.6% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
