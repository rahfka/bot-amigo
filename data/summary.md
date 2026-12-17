# Amigo-Mesure — résumé

Tirages analysés : **1959**
- Uniformité des 28 numéros : chi² = 29.25, p = 0.349 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.681 contre 4.714 attendue (p = 0.480) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.169 contre 5.143 attendu (p = 0.624) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1958 | 32.0% (théorie 32.8%) | -899 € | -23.0% (théorie -33.0%) | non |
| chauds_100 | 1958 | 32.4% (théorie 32.8%) | -1272 € | -32.5% (théorie -33.0%) | non |
| froids_100 | 1958 | 32.4% (théorie 32.8%) | -1158 € | -29.6% (théorie -33.0%) | non |
| suites | 1958 | 32.6% (théorie 32.8%) | -1509 € | -38.5% (théorie -33.0%) | non |
| repetes_bleus | 1958 | 33.2% (théorie 32.8%) | -1429 € | -36.5% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
